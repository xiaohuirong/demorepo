# Kiln 示例仓库

Kiln 跟踪 main 分支的 packages 目录。除 Kiln 自身外，初始配方来自 [xiaohuirong/lilac 的 archoream](https://github.com/xiaohuirong/lilac/tree/174ca69ed8c7b4a5ccf1f6ef65a18c719b0223ed/archoream)，独立维护。目录保留原配方、维护者信息和随包文件。

| 包目录 | 演示内容 |
|---|---|
| kiln | 从固定的 GitHub 提交构建 Kiln，安装控制台、systemd 单元和示例配置 |
| testpkg | 调整 lilac.yaml 中的 manual 值可测试调度，输出包名为 test-package-for-lilac |
| pipes.sh | AUR 版本检查、预处理和轻量构建 |
| gnome-icon-theme-symbolic | 可被其他配方引用的依赖包 |
| gnome-icon-theme | repo_depends、同仓依赖顺序和本地补丁 |
| ddns-go-bin | GitHub Release、版本替换、架构独立的源码和服务文件 |
| jftui-git | Python 钩子修改 PKGBUILD，以及 AUR、GitHub、Arch 和手动版本来源 |

建议先在控制台构建 testpkg，再试 pipes.sh。后四个目录也用于检查配置解析和构建计划，运行结果取决于沙箱中的工具及网络授权。发布需要管理员操作。演示服务不向原仓库或 AUR 推送。


## 构建 Kiln

[Kiln 源码](https://github.com/xiaohuirong/kiln) 的提交号和下载归档的 SHA-256 固定在 packages/kiln/PKGBUILD 中。更新时同时修改 _commit 和 sha256sums，按需调整 pkgver、pkgrel 及 lilac.yaml 的 manual。构建阶段使用 Cargo.lock 和离线模式，prepare 阶段需要联网。安装后默认使用本地归档示例，不自动启动服务或替换现有实例。

## Lilac 兼容性演示

- demo-lilac-trigger 模拟上游版本 2，在前置钩子里升级 pkgver，并产出两个分包。
- demo-lilac-consumer 使用 lilac.py 递增 pkgrel，通过 repo_makedepends 只选择 marker 分包。check() 要求 marker 存在，且同批生成的 extra 分包未安装。
- 启用 rebuild_dependents，并将两个包放入 compat，构建 trigger 后 Kiln 会根据 update_on_build 调度 consumer。兼容钩子需要 rootfs 和 mirror_dir。本演示只构建空文件，无需拉取第三方源码。
- 「Lilac 兼容性」页可以查看生产仓库中其他模式的静态检查和离线回放结果。Git 和 AUR 写回仍需另行配置和验收。

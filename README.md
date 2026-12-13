# Kiln 示例仓库

Kiln 跟踪 main 分支的 packages 目录。这里的配方来自 [xiaohuirong/lilac 的 archoream](https://github.com/xiaohuirong/lilac/tree/174ca69ed8c7b4a5ccf1f6ef65a18c719b0223ed/archoream)，独立维护。目录保留原配方、维护者信息和随包文件。

| 包目录 | 演示内容 |
|---|---|
| testpkg | 调整 lilac.yaml 中的 manual 值可测试调度，输出包名为 test-package-for-lilac |
| pipes.sh | AUR 版本检查、预处理和轻量构建 |
| gnome-icon-theme-symbolic | 可被其他配方引用的依赖包 |
| gnome-icon-theme | repo_depends、同仓依赖顺序和本地补丁 |
| ddns-go-bin | GitHub Release、版本替换、架构独立的源码和服务文件 |
| jftui-git | Python 钩子修改 PKGBUILD，以及 AUR、GitHub、Arch 和手动版本来源 |

建议先在控制台构建 testpkg，再试 pipes.sh。后四个目录也用于检查配置解析和构建计划，运行结果取决于沙箱中的工具及网络授权。发布需要管理员操作。演示服务不向原仓库或 AUR 推送。

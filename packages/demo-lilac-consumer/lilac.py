from lilaclib import edit_file, get_pkgver_and_pkgrel, update_pkgrel


def pre_build():
    assert get_pkgver_and_pkgrel()[0] == '1'
    for line in edit_file('PKGBUILD'):
        print(line)
    update_pkgrel()

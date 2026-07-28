from api.pkg_api import PkgApi

def runner():
    pkg = PkgApi()
    pkg.run()
    input("PRECIONE ENTER PARA FECHAR")


if __name__ == "__main__":
    runner()

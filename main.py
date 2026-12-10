from database import init_db
from ui import menu


def main():
    init_db()
    menu()
    

if __name__ == "__main__":
    main()

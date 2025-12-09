#импорты
import Euclid
import notation
import pascal
import perfection

#наша функция
def main():
    #задаем какой файл будем открывать
    x = int(input("Выберите файл : Euclid(1), notations(2) , pascal(3), perfection(4) "))
    match x:
        #наши выборы
        case 1 :
            Euclid.main()
        case 2 :
            notation.main()
        case 3 :
            pascal.main()
        case 4 : 
            perfection.main()
        case _:
            print("Не верный ввод")
    
#для иного файла
if __name__ == '__main__':
    main()
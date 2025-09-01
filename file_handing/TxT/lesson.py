# try :
#     with open("a2", "x", encoding="utf - 8") as file:
#         file.write('hello')
#
#     with open("a2", "x", encoding="utf - 8") as file:
#         file.write('hello')
# except Exception:
#     print('файл повторяется')


#
# with open("a3","w", encoding="utf -8") as f:
#     f.write('salam aleiqum')
# with open("a3","r", encoding= "utf - 8") as f:
#     print(f.read())
#
# with open("a5", "w", encoding= "utf - 8 ") as t:
#     t.write('Lorem Ipsum is simply dummy text of ')

# #
# with open("a1", "w", encoding= "utf - 8 ") as r:
#     r.write('Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry')
# with open("a1", "r", encoding= "utf - 8 ") as r:
#      print(r.readline(75))
#      print(r.readline())
#
# with open('you', "r",encoding="utf - 8") as r:
#     a = r.readline()
#     print(len(a))
#
# with open('you', "r",encoding="utf - 8") as r:
#     f = r.readlines()
#     print(len(f))
#
# with open('you', "r",encoding="utf - 8") as r:
#     s = r.read()
#     x = s.split()


def func():
    books = [
        {'title:': 'Мастер',
         'author' :'Пушкин',
         'year' : 2009 },
        {'title:': 'Хамелеон',
         'author' :'Чехов',
         'year' : 2000}


    ]

    menu = input("ВВывл")
    if menu == "dsafk":
        remove_book = input('dsff')
        for i in books:
            for k,v in i.items():
                if k == remove_book:
                    books.remove(i)
                    print(books)


func()
    






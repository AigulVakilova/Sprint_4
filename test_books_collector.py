import pytest
from main import BooksCollector

class TestBooksCollector:

    # добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_genre, который нам возвращает метод get_books_genre, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # добавление книги с некорректным именем
    @pytest.mark.parametrize("name", ["", "a" * 41, "Очень длинное название книги больше сорока символов"])
    def test_add_new_book_invalid_name_not_added(self, name):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # пытаемся добавить книгу с некорректным именем
        collector.add_new_book(name)

        # проверяем, что книга с некорректным именем не добавилась
        assert name not in collector.get_books_genre()

    # добавление дубликата
    def test_add_new_book_duplicate_not_added(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем книгу один раз
        collector.add_new_book('Маленький принц')
        # пытаемся добавить дубликат
        collector.add_new_book('Маленький принц')

        # проверяем, что добавилась только одна книга
        assert len(collector.get_books_genre()) == 1

    # установка жанра существующей книге
    def test_set_book_genre_successfully(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем книгу в библиотеку
        collector.add_new_book('Под куполом')
        # устанавливаем жанр книги
        collector.set_book_genre('Под куполом', 'Фантастика')

        # проверяем, что жанр установлен правильно
        assert collector.get_book_genre('Под куполом') == 'Фантастика'

    # получение списка книг с определенным жанром
    @pytest.mark.parametrize('genre, expected_books', [
    ('Фантастика', ['Ведьмак', 'Хроники Нарнии']),
    ('Детективы', ['Безмолвный пациент']),
    ('Ужасы', [])
    ])
    def test_get_books_with_specific_genre_returns_correct_books(self, genre, expected_books):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем три книги в библиотеку
        collector.add_new_book('Ведьмак')
        collector.add_new_book('Хроники Нарнии')
        collector.add_new_book('Безмолвный пациент')
        # устанавливаем жанры книг
        collector.set_book_genre('Ведьмак', 'Фантастика')
        collector.set_book_genre('Хроники Нарнии', 'Фантастика')
        collector.set_book_genre('Безмолвный пациент', 'Детективы')
        # получаем книги указанного жанра
        result = collector.get_books_with_specific_genre(genre)

        # проверяем правильный результат
        assert result == expected_books

    # установка жанра для несуществующей книги
    def test_set_book_genre_book_not_exists_returns_none(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # пытаемся установить жанр несуществующей книги
        collector.set_book_genre('Дюна', 'Фантастика')

        # проверяем, что жанр не установлен (книга не существует)
        assert collector.get_book_genre('Дюна') is None

    #установка недопустимого жанра книге
    def test_set_book_genre_invalid_genre_not_changed(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем книгу в библиотеку
        collector.add_new_book('Сумерки')
        # пытаемся установить недопустимый жанр
        collector.set_book_genre('Сумерки', 'Драма')

        # проверяем, что жанр не изменился (остался пустой строкой)
        assert collector.get_book_genre('Сумерки') == ''

    # добавление книги в избранное
    def test_add_book_in_favorites(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем книгу в библиотеку
        collector.add_new_book("Гарри Поттер")
        # добавляем книгу в избранное
        collector.add_book_in_favorites("Гарри Поттер")

        # проверяем, что книга добавлена в избранное
        assert collector.get_list_of_favorites_books() == ['Гарри Поттер']

     # удаление книги из избранного
    def test_delete_book_from_favorites(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем книгу в библиотеку
        collector.add_new_book("Анна Каренина")
        # добавляем книгу в избранное
        collector.add_book_in_favorites("Анна Каренина")
        # удаляем книгу из избранного
        collector.delete_book_from_favorites('Анна Каренина')

        # проверяем, что избранное стало пустым
        assert collector.get_list_of_favorites_books() == []

    #удаление книги, которой нет в избранном
    def test_delete_book_from_favorites_not_in_favorites(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем книгу в библиотеку
        collector.add_new_book("Тарзан")
        # пытаемся удалить книгу из избранного
        collector.delete_book_from_favorites("Тарзан")

        # проверяем, что избранное осталось пустым
        assert collector.get_list_of_favorites_books() == []

    # получение пустого списка избранного
    def test_get_list_of_favorites_books_empty(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # получаем список избранного без добавления книг
        favorites = collector.get_list_of_favorites_books()

        # проверяем, что список избранного пустой
        assert favorites == []

    # получение книг, подходящих для детей
    def test_get_books_for_children(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем детские книги разных жанров
        collector.add_new_book('Путешествие Алисы')
        collector.add_new_book('Живая шляпа')
        collector.add_new_book('Скелет в шкафу')
        # устанавливаем жанры книг
        collector.set_book_genre('Путешествие Алисы', 'Фантастика')
        collector.set_book_genre('Живая шляпа', 'Комедии')
        collector.set_book_genre('Скелет в шкафу', 'Ужасы')
        # получаем книги для детей
        children_books = collector.get_books_for_children()
        # проверяем, что возвращаются только детские книги
        assert children_books == ['Путешествие Алисы', 'Живая шляпа']

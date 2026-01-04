# Sprint_4
# Тестирование приложения BooksCollector

## Реализованные тесты

### ✅ Добавление книг
- `test_add_new_book_add_two_books` — добавление двух книг
- `test_add_new_book_invalid_name_not_added` — добавление книги с некорректным именем (пустое название, >40 символов)
- `test_add_new_book_duplicate_not_added` — добавление дубликата книги

### ✅ Работа с жанрами
- `test_set_book_genre_successfully` — установка жанра существующей книге
- `test_set_book_genre_book_not_exists_returns_none` — установка жанра для несуществующей книги
- `test_set_book_genre_invalid_genre_not_changed` — установка недопустимого жанра книге
- `test_get_books_with_specific_genre_returns_correct_books` — получение списка книг с определенным жанром

### ✅ Избранное
- `test_add_book_in_favorites` — добавление книги в избранное
- `test_delete_book_from_favorites` — удаление книги из избранного
- `test_delete_book_from_favorites_not_in_favorites` — удаление несуществующей книги из избранного
- `test_get_list_of_favorites_books_empty` — получение пустого списка избранного

### ✅ Книги для детей
- `test_get_books_for_children` — получение книг, подходящих для детей

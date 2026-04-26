# Git Workflow для проекта SFMShop

## Использованные команды Git
- git init - инициализация репозитория
- git add - добавление файлов в staging area
- git checkout -b - создание и переключение на новую ветку
- git rebase - перебазирование коммитов в другую ветку(линейная история)
- git merge - слияние двух веток
- git commit - создание коммита, сохранение измений
- git push - отправка изменений в удаленный репозиторий
- git pull - обновить изменения из удаленного репозитория
- git log - история коммитов
- git branch - показать и создать ветки


## Созданные ветки
- main - основная ветка проекта
- feature/add-discount-system - ветка для системы скидок
- feature/test-conflict - ветка для намеренного создания конфликта перед слиянием в master
- feature/test-rebase - ветка для тестирования команды rebase
- feature/add-email-validation - ветка для добавления метода валидации email
- feature/test-stash - тестирование команды git stash, добавление .gitignore

## Разрешенные конфликты
- Конфликт в src/models/product.py при слиянии feature/test-conflict
объединены версии get_total_price

## Стратегия работы с ветками
...
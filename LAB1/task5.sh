#!/bin/bash
if [ "$#" -ne 2 ]; then
    echo "Ошибка: требуется два параметра: строка и файл" >&2
    echo "Использование: $0 <строка> <файл>" >&2
    exit 1
fi

pattern="$1"
file="$2"

if [ -z "$pattern" ]; then
    echo "Ошибка: строка поиска не должна быть пустой" >&2
    exit 2
fi

if [ ! -f "$file" ]; then
    echo "Ошибка: файл '$file' не существует или не является обычным файлом" >&2
    exit 3
fi

count=$(grep -F -c -- "$pattern" "$file" || true)
echo "Количество строк, содержащих '$pattern': $count"

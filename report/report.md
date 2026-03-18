# Отчёт по итоговой работе
## Тема: Проектирование распределённой базы данных с шардингом

---

## 1. Цель работы

Целью работы является разработка базы данных с горизонтальным масштабированием, 
реализация клиентского интерфейса и проведение нагрузочного тестирования. 
Данная работа - продолжение итоговой работы за первое полугодие:
https://docs.google.com/document/d/178dc6_wxegdYC1FRpiHG5T5m9YeFMwZTWyA5Fium_Iw/edit?tab=t.0

---

## 2. Схема базы данных

Использована MongoDB.

Коллекции:
- students
- teachers
- courses
- grades

Связи:
- student_id
- teacher_id
- course_code

---

## 3. Реализация шардинга

### Архитектура:
- 1 config server
- 2 shard
- 1 mongos

### Выбор ключа:
Использован hashed shard key по полю student_id в связи с:
- равномерным распределением данных
- высокой частотой запросов по студентам

### Шардируемые коллекции:
- grades
- students

### Команды шардинга:
запуск config server
mongod --configsvr --replSet configReplSet --port 27019 --dbpath /data/configdb

запуск shard 1:
mongod --shardsvr --replSet shard1 --port 27018 --dbpath /data/shard1

запуск shard 2:
mongod --shardsvr --replSet shard2 --port 27020 --dbpath /data/shard2

запуск mongos:
mongos --configdb configReplSet/localhost:27019 --port 28000

Инициализация в init-shardings.js

### Обоснование выбора shard key
Использован hashed ключ:
- равномерное распределение данных
- отсутствие hotspot'ов
- частые запросы по student_id

Недостаток:
- плохая поддержка range-запросов

---

## 4. Клиентский интерфейс

Реализован CLI на Python:
- просмотр оценок
- добавление оценок
- аналитика

Пример работы:
- 
![img.png](../screenshots/terminal/img.png)

---

## 5. Нагрузочное тестирование

### Принципы:
- многопоточная вставка
- измерение throughput (ops/sec)

### Результаты:
![load_test_results.png](../load_test/load_test_results.png)
![performance.png](../performance.png)

С увеличением числа потоков производительность растёт, затем стабилизируется из-за ограничений системы.

---

## 6. Вывод
Шардинг позволяет:
- масштабировать систему
- увеличивать производительность

Недостатки:
- сложность настройки
- увеличение накладных расходов

## 7. Запуск
- docker-compose up -d - запуск кластера mongodb
- docker exec -it configsvr mongosh --port 27019
  rs.initiate({
  _id: "configReplSet",
  configsvr: true,
  members: [{ _id: 0, host: "configsvr:27019" }]
  }) - инициализация replicaSet
- docker exec -it shard1 mongosh --port 27018
  rs.initiate({
  _id: "shard1ReplSet",
  members: [{ _id: 0, host: "shard1:27018" }]
  }) - shard 1
- docker exec -it shard2 mongosh --port 27020
  rs.initiate({
  _id: "shard2ReplSet",
  members: [{ _id: 0, host: "shard2:27020" }]
  }) - shard 2
- docker exec -it mongos mongosh - настройка шардинга
- sh.addShard("shard1ReplSet/shard1:27018")
- sh.addShard("shard2ReplSet/shard2:27020") - добавление шардов
- sh.enableSharding("university") - включение шардинга БД
- sh.shardCollection("university.grades", { student_id: "hashed" }) - шардирование коллекции
- sh.status() - проверка состояния кластера
- python main.py - запуск клиентского приложения
- python tests/load_test.py - запуск нагрузочного тестирования
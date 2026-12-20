<div align="center">

# ДОМАШНЕЕ ЗАДАНИЕ
## ПО ДИСЦИПЛИНЕ «АРХИТЕКТУРА АППАРАТНЫХ СРЕДСТВ»
### **Тема: «BIOS / UEFI»**<br>

| | |
| :--- | :--- |
| Студент: | Станчинская Соня |
| Группа: | 9/2-РПО-25/3 (РПО9-3) |

![screenshot](../../meow.png)

Задание: [тык](./bios_dz.html)

</div>


## Выбранное устройство: ThinkPad L13 Yoga (20R5,20R6,20R8)

### Задача 1. Включение аппаратной виртуализации (Intel VT-x / AMD-V)

<div align="center">

![screenshot](screenshots/image1.png)

>Было включено

>На этой модели настройка находилась на другом пути: Security -> Virtualization -> Intel(R) Virtualization Technology

</div>


### Задача 2. Проверка статуса TPM и его связь с BitLocker

<div align="center">

![screenshot](screenshots/image2.png)

>Включен

>Security -> Security Chip -> Security Chip

</div>


### Задача 3. Настройка поведения при потере питания (After Power Loss)

<div align="center">

![screenshot](screenshots/image3.png)

>After Power Loss нет...может потому что ноутбуки имеют батарейку и при отключении от сети переходят на нее...или эта функция для ноутов с нерабочей батареей?.. Но все равно этого пункта не нашлось... Ближайшее по смыслу, что нашла - Power On with AC Attach. Было выключено.

> Config -> Power -> Power On with AC Attach

</div>


### Задача 4. Отключение Secure Boot и проверка последствий

<div align="center">

![screenshot](screenshots/image4.png)
БУМ выкл
![screenshot](screenshots/image4_1.png)
БУМ вкл обратно
![screenshot](screenshots/image4_2.png)
![screenshot](screenshots/image4_3.png)

> Security -> Secure Boot

</div>


### Задача 5. Настройка порядка загрузки через Fast Boot

<div align="center">

![screenshot](screenshots/image5.png)

> Тут называется не Fast Boot, а Boot Mode где выбран quick - то есть включена быстрая загрузка

![screenshot](screenshots/image5_1.png)

> При отключении все в меню Boot осталось доступным. После было возвращено в quick режим.

>Startup -> Boot Mode

</div>


### Задача 6. Установка пароля на включение (Power-On Password)

<div align="center">

![screenshot](screenshots/image6.png)

> Security -> Password -> Power-On Password

</div>


### Задача 7. Настройка SATA Controller Mode для установки ОС

<div align="center">

![screenshot](screenshots/image7.png)

> Переключение на RAID недоступно, но есть RST

> Config -> Storage -> Controller Mode

</div>


### Задача 8. Просмотр и очистка системного журнала событий (Event Log)

<div align="center">

![screenshot](screenshots/image8.png)

> Нет журнала... нигде...

</div>


### Задача 9. Восстановление заводских настроек с сохранением пользовательских данных

<div align="center">

![screenshot](screenshots/image9.png)

>Restart -> Load Setup Defaults

![screenshot](screenshots/image9_1.png)

> Security -> ThinkShield secure wipe

</div>


### Задача 10. Полный сценарий: подготовка нового сотрудника (IT-администратор)

<div align="center">

№1 Включить аппаратную виртуализацию (для будущих VM).

![screenshot](screenshots/image10_1.png)

№2 Включить TPM (для BitLocker).

![screenshot](screenshots/image10_2.png)

№3 Установить Power-On Password (физическая защита).

![screenshot](screenshots/image10_3.png)

№4 Отключить Fast Boot (чтобы сотрудник мог загрузиться с USB при необходимости).

![screenshot](screenshots/image10_4.png)

№5 Настроить After Power Loss → Power On (рабочая станция должна включаться после сбоя питания).

![screenshot](screenshots/image10_5.png)

№6 Сохранить и выйти (F10). При повторном входе проверить все настройки. Затем сбросить пароль и вернуть Fast Boot.

![screenshot](screenshots/image10_6.png)

> сохранить и выйти. После повторной загрузки все настройки остались

![screenshot](screenshots/image10_6_1.png)
![screenshot](screenshots/image10_6_2.png)

> Сброс пароля и возвращение Fast Boot
</div>
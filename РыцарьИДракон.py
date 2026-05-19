from random import randint
from time import sleep

Swords = {
    'ниче' : {
        'Урон' : 2,
        'Рарность' : 0
    },
    'Деревянный меч' : {
        'Урон' : 10,
        'Рарность' : 1
    },
    'Стальной меч' : {
        'Урон' : 40,
        'Рарность' : 3
    },
    'Меч гатса' : {
        'Урон' : 160,
        'Рарность' : 8
    },
    'BFG-9000' : {
        'Урон' : 500,
        'Рарность' : 9
    }
}

Enemies = {
    'Дракон с палкой' : {
        'Урон' : 5,
        'Рарность' : 0,
        'Здоровье' : 200
    },
    'Стальной дракон с палкой' : {
        'Урон' : 10,
        'Рарность' : 5,
        'Здоровье' : 500
    },
    'Гатс' : {
        'Урон' : 33,
        'Рарность' : 8,
        'Здоровье' : 200
    },
    'Алдуин' : {
        'Урон' : 49,
        'Рарность' : 9,
        'Здоровье' : 1000
    }
}

class GameObject:
    def __init__(self, name):
        self.name = name


class Player(GameObject):
    def __init__(self, name, player_class):
        super().__init__(name)
        self.hp = 100
        self.player_class = player_class
        self.equipment = 'ниче'
        self.cheater = 0

    def take(self, item):
        self.inventory.append(item)


class Enemy(GameObject):
    def __init__(self, name):
        super().__init__(name)
        self.hp = Enemies[name]['Здоровье']
        self.dmg = Enemies[name]['Урон']


def randomize_weapon_or_enemy(dictionary):
    number = randint(0, 9)
    # print('Рарность:', number)
    for i in range(len(dictionary)-1, -1, -1):
        if number >= list(list(dictionary.values())[i].values())[1]:
            return list(dictionary)[i]


def fight():
    enemy = Enemy(randomize_weapon_or_enemy(Enemies))
    print(f'На вас напал {enemy.name}! Дайте ему отпор!\n')

    while True:
        print(f'Ваше хп: {player.hp}\nхп врага: {enemy.hp}')
        action = input('Выберите действие:\n1 - атаковать врага\n2 - сравнить силы\n')

        if action == '1':
            if enemy.hp <= Swords[player.equipment]['Урон']:
                print('Вы победили! Ваше здоровье было восстановлено.')
                del enemy
                player.hp = 100
                _ = input('Нажмите Enter для продолжения')
                break
            enemy.hp -= Swords[player.equipment]['Урон']/player.player_class
            print('Вы успешно атаковали врага!\n')
        if action == '2':
            print(f'Ваше оружие: {player.equipment}. Урон: {Swords[player.equipment]['Урон']}.')
            print(f'Враг: {enemy.name}. Урон: {enemy.dmg}.\n')
            sleep(3)
        elif action == 'BAGUVIX' or action == 'baguvix':
            player.hp = 666666
            player.cheater = 1
        elif action == 'AEZAKMI' or action == 'aezakmi':
            print('Враг потерял к вам интерес.')
            sleep(2)
            player.hp = 100
            player.cheater = 1
            break
        elif action == 'IDKFA' or action == 'idkfa':
            print('...Против всех исчадий ада...\n')
            sleep(2)
            player.equipment = 'BFG-9000'
            player.cheater = 1
        else:
            print('1 или 2!!!\n')

        enemy_attacks = randint(0,1)
        if enemy_attacks == 1:
            player.hp -= enemy.dmg
            print('Враг атаковал вас!')
            if player.hp <= 0:
                action = input('Вы погибли.\nGAME OVER\nНажмите Enter, чтобы начать сначала')
                break


while True:
    # Создание перса
    print('Добро пожаловать в \"Рыцарь и дракон\"!')
    player_name = input('Введите имя: ')
    print('Ваше имя: Игнат.')
    while True:
        player_class = input('\nКлассы:\n1 - рыцарь\n2 - не рыцарь\nВыберите класс: ')
        if player_class == '1':
            player_class = 1
            print('Отличный выбор!')
            break
        elif player_class == '2':
            player_class = 2
            break
        else:
            print('1 или 2!!!')
    print()
    player = Player(player_name, player_class)
    player.equipment = randomize_weapon_or_enemy(Swords)

    # Начало игры
    print(f'Неважно, кем вы были раньше.', end = ' ')
    sleep(2)
    print('Неважно, и ваше будущее.', end = ' ')
    sleep(1.5)
    print('Важно лишь одно:', end = ' ')
    sleep(1.4)
    print('нужно закрыть долг по программированию.')
    sleep(2)
    print(f'Вы вышли из дома, взяв с собой {player.equipment} и пошли на автобусную остановку.', end = ' ')
    sleep(2.5)
    print('Придя на остановку, случилось кое-что ужасное.')
    sleep(2.3)

    fight()
    if player.hp <= 0:
        continue
    sleep(1.5)
    print('\nПосле такого тяжелого (или не очень) боя приехал автобус и вы вошли в него.', end=' ')
    sleep(2)
    print('Автобус тронулся.', end = '\n')
    sleep(1.2)
    print('На одной из остановок зашел контроллер и подошел к вам.', end = ' ')
    sleep(2)
    print('Вы показываете ему ваш билет', end = '')
    sleep(2)
    print(', но ему это не нужно.', end = ' ')
    sleep(1)
    print('Ему нужна ваша жизнь!')
    sleep(1.3)
    fight()
    if player.hp <= 0:
        continue
    sleep(1.5)
    print('\nДоехав до остановки вы идете до универа.', end = '\n')
    sleep(1.5)
    print('Вы заходите', end = ' ')
    sleep(2)
    print('и осознаете, что забыли пропуск.', end = '')
    sleep(2.5)
    print('\nНо не беда!',end = ' ')
    sleep(1)
    print('Вы уговориваете проходящего через турникет студента пустить вас по его пропуску.', end = ' ')
    sleep(2.9)
    print('Вы проходите дальше как вдруг, он говорит вам:')
    sleep(3)
    fight()
    if player.hp <= 0:
        continue
    sleep(1.5)
    print('\nВы подходите к двери кабинета, дергаете ручку и...')
    sleep(2)
    if player.cheater == 1:
        if randint(0,1) == 1:
            print('Дверь закрыта. Препод не пришел на пару.')
            _ = input('GAME OVER\nНажмите Enter, чтобы начать сначала.')
            continue
    print('Дверь открылась.', end = ' ')
    sleep(2)
    print('Препод вас увидел и не узнал.', end = ' ')
    sleep(2.3)
    print('Вы медленно идете к нему.', end = ' ')
    sleep(2.7)
    print('Подходите', end = '')
    sleep(2.5)
    print(', а он вам говорит.', end = '')
    sleep(0.5)
    print('.', end = '')
    sleep(0.5)
    print('.', end = '')
    sleep(0.5)
    print('.', end='')
    sleep(0.5)
    print('.', end='')
    sleep(0.5)
    print('.', end='')
    sleep(0.5)
    print(' Игра окончена. Конец семестра. Приходите в следующем.')
    _ = input('Нажмите Enter, чтобы начать сначала')
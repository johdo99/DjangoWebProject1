from django.db import migrations
from django.contrib.auth.hashers import make_password
from datetime import datetime

def populate_data(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Blog = apps.get_model('app', 'Blog')
    Comment = apps.get_model('app', 'Comment')

    # --- 1. Создаем пользователей ---
    # Пароль для всех: password123
    common_password = make_password('password123')

    users_data = [
        {
            'username': 'eco_guide', 
            'first_name': 'Алексей', 
            'last_name': 'Гид', 
            'email': 'admin@ecoway.com', 
            'is_staff': True, 
            'is_superuser': True
        },
        {
            'username': 'forest_walker', 
            'first_name': 'Мария', 
            'last_name': 'Лесная', 
            'email': 'maria@mail.com', 
            'is_staff': False, 
            'is_superuser': False
        },
        {
            'username': 'mountain_lover', 
            'first_name': 'Дмитрий', 
            'last_name': 'Вершинин', 
            'email': 'dmitry@mail.com', 
            'is_staff': False, 
            'is_superuser': False
        },
    ]

    user_objects = {}
    
    for u in users_data:
        user, created = User.objects.get_or_create(username=u['username'])
        if created:
            user.password = common_password
            user.first_name = u['first_name']
            user.last_name = u['last_name']
            user.email = u['email']
            user.is_staff = u['is_staff']
            user.is_superuser = u['is_superuser']
            user.date_joined = datetime.now()
            user.save()
        user_objects[u['username']] = user

    # --- 2. Создаем статьи блога ---
    posts_data = [
        {
            'title': 'Тропа через Альпы: взгляд изнутри',
            'description': 'Незабываемое путешествие через горные перевалы, где воздух чист, а виды захватывают дух. Советы по экипировке.',
            'content': 'Наше путешествие началось рано утром. Альпы встретили нас прохладой и туманом, но уже к обеду солнце осветило заснеженные пики.\n\nМы прошли более 15 километров, наслаждаясь тишиной и величественностью природы. Встретили горных козлов и редкие виды птиц. Это маршрут средней сложности, но он требует хорошей треккинговой обуви и подготовки.\n\nСамым сложным участком был подъем на перевал высотой 2500 метров, но вид, открывшийся оттуда, стоил каждого шага.',
            'image': 'mountain.jpg',
            'posted': datetime(2025, 5, 15, 10, 0)
        },
        {
            'title': 'Тайны Карельского леса',
            'description': 'Густые леса, мхи и зеркальные озера. Почему Карелия — это место, где время останавливается.',
            'content': 'Карелия — это любовь с первого взгляда. Мы разбили лагерь на берегу Ладожского озера. Вокруг — вековые сосны и мягкий ковер из мха, на котором можно спать даже без коврика.\n\nВечером мы готовили ужин на костре и слушали шум прибоя, который здесь звучит совсем как морской. Здесь чувствуешь полное единение с природой.\n\nОбязательно посетите мраморный каньон Рускеала, если будете в этих краях, но старайтесь приезжать в будни, чтобы избежать толп туристов.',
            'image': 'forest.jpg',
            'posted': datetime(2025, 6, 20, 14, 30)
        },
        {
            'title': 'Гайд: Первая ночевка в палатке',
            'description': 'Как подготовиться к своему первому кемпингу, не замерзнуть ночью и не нанести вред природе.',
            'content': 'Кемпинг — это искусство. Главное правило нашего клуба: "Не оставляй следов".\n\nМы собрали топ-5 советов для новичков:\n1. Всегда берите с собой плотные мешки для мусора. Увозите больше, чем привезли.\n2. Не используйте химические средства для мытья посуды в реках — используйте песок или био-средства.\n3. Ставьте палатку на твердой поверхности, чтобы не повредить растительность.\n4. Огонь разводите только в специально оборудованных кострищах.\n5. Наслаждайтесь тишиной леса, а не громкой музыкой из колонки.',
            'image': 'camping.jpg',
            'posted': datetime(2025, 7, 10, 9, 15)
        }
    ]

    post_objects = []
    for p in posts_data:
        post, created = Blog.objects.get_or_create(
            title=p['title'],
            defaults={
                'description': p['description'],
                'content': p['content'],
                'image': p['image'],
                'posted': p['posted']
            }
        )
        post_objects.append(post)

    # --- 3. Создаем комментарии ---
    comments_data = [
        {'post_idx': 0, 'user': 'forest_walker', 'text': 'Фотографии просто потрясающие! Мечтаю пройти этот маршрут следующим летом.'},
        {'post_idx': 0, 'user': 'mountain_lover', 'text': 'Был там в прошлом году. Подъем действительно непростой, но на вершине есть отличная хижина с чаем!'},
        {'post_idx': 1, 'user': 'eco_guide', 'text': 'Карелия прекрасна в любое время года. Спасибо за такой атмосферный отчет!'},
        {'post_idx': 2, 'user': 'forest_walker', 'text': 'Очень полезные советы для новичков. Пункт про музыку — в самое сердце, тишина в лесу бесценна.'},
        {'post_idx': 2, 'user': 'mountain_lover', 'text': 'Добавлю от себя: не забудьте хороший спальник, ночи даже летом бывают холодными.'},
    ]

    for c in comments_data:
        # Проверяем, чтобы не создавать дубликаты комментариев
        if not Comment.objects.filter(text=c['text'], author=user_objects[c['user']]).exists():
            Comment.objects.create(
                post=post_objects[c['post_idx']],
                author=user_objects[c['user']],
                text=c['text'],
                date=datetime.now()
            )

class Migration(migrations.Migration):

    dependencies = [
        ('app', '0001_initial'), # Зависимость от предыдущей миграции
    ]

    operations = [
        migrations.RunPython(populate_data),
    ]
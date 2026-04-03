from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Student',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100)),
                ('email', models.EmailField(max_length=254, unique=True)),
                ('phone', models.CharField(max_length=15)),
                ('course', models.CharField(choices=[
                    ('CSE', 'Computer Science & Engineering'),
                    ('EEE', 'Electrical & Electronic Engineering'),
                    ('BBA', 'Business Administration'),
                    ('ENG', 'English Literature'),
                    ('MED', 'Medical Science'),
                    ('LAW', 'Law'),
                    ('ARC', 'Architecture'),
                    ('PHY', 'Physics'),
                    ('CHM', 'Chemistry'),
                    ('MTH', 'Mathematics'),
                ], max_length=10)),
                ('enrollment_date', models.DateField(auto_now_add=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
    ]

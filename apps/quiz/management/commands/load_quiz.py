"""
Management command to load sample quiz questions.
Usage: python manage.py load_quiz
"""

from django.core.management.base import BaseCommand
from apps.quiz.models import Quiz
from apps.countries.models import Country


QUIZ_DATA = [
    {
        "question_type": "capital",
        "question_text": "What is the capital of Tajikistan?",
        "correct_answer": "Dushanbe",
        "option_1": "Dushanbe",
        "option_2": "Bishkek",
        "option_3": "Tashkent",
        "option_4": "Astana",
        "country_name": "Tajikistan",
        "difficulty": "easy",
    },
    {
        "question_type": "flag",
        "question_text": "Which country has a white-and-red flag with a Maple Leaf in the center?",
        "correct_answer": "Canada",
        "option_1": "Canada",
        "option_2": "USA",
        "option_3": "Japan",
        "option_4": "India",
        "country_name": "Canada",
        "difficulty": "easy",
    },
    {
        "question_type": "currency",
        "question_text": "What is the currency of Japan?",
        "correct_answer": "Yen (JPY)",
        "option_1": "Yen (JPY)",
        "option_2": "Won (KRW)",
        "option_3": "Yuan (CNY)",
        "option_4": "Pesos (MXN)",
        "country_name": "Japan",
        "difficulty": "medium",
    },
    {
        "question_type": "population",
        "question_text": "Which country is the most populous in the world as of 2026?",
        "correct_answer": "China",
        "option_1": "China",
        "option_2": "India",
        "option_3": "USA",
        "option_4": "Russia",
        "country_name": "China",
        "difficulty": "easy",
    },
    {
        "question_type": "capital",
        "question_text": "Which city is the capital of Australia?",
        "correct_answer": "Canberra",
        "option_1": "Sydney",
        "option_2": "Melbourne",
        "option_3": "Canberra",
        "option_4": "Perth",
        "country_name": "Australia",
        "difficulty": "medium",
    },
    {
        "question_type": "photo",
        "question_text": "In which country can you find the Pyramids of Giza?",
        "correct_answer": "Egypt",
        "option_1": "Egypt",
        "option_2": "Mexico",
        "option_3": "India",
        "option_4": "Brazil",
        "country_name": "Egypt",
        "difficulty": "easy",
    },
    {
        "question_type": "capital",
        "question_text": "What is the capital of Brazil?",
        "correct_answer": "Brasília",
        "option_1": "Rio de Janeiro",
        "option_2": "São Paulo",
        "option_3": "Brasília",
        "option_4": "Salvador",
        "country_name": "Brazil",
        "difficulty": "medium",
    },
    {
        "question_type": "currency",
        "question_text": "Which currency is used in Nigeria?",
        "correct_answer": "Naira (NGN)",
        "option_1": "Naira (NGN)",
        "option_2": "Rand (ZAR)",
        "option_3": "EGP",
        "option_4": "Pound",
        "country_name": "Nigeria",
        "difficulty": "medium",
    },
]


class Command(BaseCommand):
    help = "Load sample quiz questions into the database."

    def add_arguments(self, parser):
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Clear existing quiz questions before loading",
        )

    def handle(self, *args, **options):
        if options["clear"]:
            count = Quiz.objects.count()
            Quiz.objects.all().delete()
            self.stdout.write(self.style.WARNING(f"Deleted {count} existing quiz questions."))

        created = 0
        skipped = 0

        for data in QUIZ_DATA:
            country_name = data.pop("country_name")
            try:
                country = Country.objects.get(name=country_name)
            except Country.DoesNotExist:
                self.stdout.write(self.style.ERROR(f"Country {country_name} not found. Skipping question."))
                skipped += 1
                continue

            Quiz.objects.get_or_create(
                question_text=data["question_text"],
                country=country,
                defaults=data,
            )
            created += 1

        self.stdout.write(self.style.SUCCESS(
            f"✅ Done! Successfully processed {created} quiz questions ({skipped} skipped)."
        ))

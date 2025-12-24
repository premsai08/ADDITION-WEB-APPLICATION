"""
Database seed script to populate initial data for the Addition Learning App
Run with: python manage.py shell < seed_data.py
"""

from api.models import Module, Lesson, Activity, Question, Badge, Reward
import json

print("Starting database seeding...")

# Create Module 1: Number Foundations
module1, _ = Module.objects.get_or_create(
    number=1,
    defaults={
        'title': 'Number Foundations',
        'description': 'Learn to recognize numbers, count objects, and understand basic number concepts.',
        'grade_level': 'K',
        'order_index': 1,
        'icon': '🔢',
        'color': '#4F46E5',
        'estimated_duration_minutes': 45,
    }
)
print(f"Created/Updated: {module1}")

# Create Lesson 1.1: Number Recognition
lesson1_1, _ = Lesson.objects.get_or_create(
    module=module1,
    order_index=1,
    defaults={
        'title': 'Number Recognition (0-10)',
        'description': 'Learn to identify and recognize numbers from 0 to 10.',
        'lesson_type': 'tutorial',
        'content': {
            'introduction': 'Let\'s learn about numbers!',
            'objectives': ['Recognize numerals 0-10', 'Match numbers to quantities']
        },
        'estimated_duration_minutes': 15,
    }
)
print(f"Created/Updated: {lesson1_1}")

# Create Activity 1.1.1: Number Recognition Quiz
activity1_1_1, _ = Activity.objects.get_or_create(
    lesson=lesson1_1,
    order_index=1,
    defaults={
        'title': 'Find the Number',
        'activity_type': 'quiz',
        'instructions': 'Look at the picture and select the correct number!',
        'difficulty': 'easy',
        'points_possible': 10,
        'mastery_threshold': 0.8,
        'config': {
            'time_limit': None,
            'allow_retry': True,
            'show_hints': True,
        }
    }
)
print(f"Created/Updated: {activity1_1_1}")

# Create questions for the activity
questions_data = [
    {
        'question_text': 'How many apples do you see? 🍎🍎🍎',
        'question_type': 'multiple_choice',
        'correct_answer': '3',
        'choices': ['1', '2', '3', '4'],
        'explanation': 'Count the apples: 1, 2, 3. There are 3 apples!',
        'hint': 'Count each apple carefully!',
        'order_index': 1,
        'difficulty_level': 'easy',
    },
    {
        'question_text': 'How many stars do you see? ⭐⭐⭐⭐⭐',
        'question_type': 'multiple_choice',
        'correct_answer': '5',
        'choices': ['3', '4', '5', '6'],
        'explanation': 'Count the stars: 1, 2, 3, 4, 5. There are 5 stars!',
        'hint': 'Touch each star as you count!',
        'order_index': 2,
        'difficulty_level': 'easy',
    },
]

for q_data in questions_data:
    question, created = Question.objects.get_or_create(
        activity=activity1_1_1,
        order_index=q_data['order_index'],
        defaults=q_data
    )
    if created:
        print(f"Created question: {question.question_text[:30]}...")

# Create Lesson 1.2: Counting Practice
lesson1_2, _ = Lesson.objects.get_or_create(
    module=module1,
    order_index=2,
    defaults={
        'title': 'Counting with Ten Frames',
        'description': 'Use ten frames to practice counting and visualizing numbers.',
        'lesson_type': 'practice',
        'content': {
            'introduction': 'Ten frames help us see numbers clearly!',
            'objectives': ['Use ten frames', 'Count accurately to 10']
        },
        'estimated_duration_minutes': 15,
    }
)
print(f"Created/Updated: {lesson1_2}")

# Create Activity 1.2.1: Ten Frame Practice
activity1_2_1, _ = Activity.objects.get_or_create(
    lesson=lesson1_2,
    order_index=1,
    defaults={
        'title': 'Ten Frame Fun',
        'activity_type': 'ten_frame',
        'instructions': 'Make the number shown using the ten frame!',
        'difficulty': 'easy',
        'points_possible': 10,
        'config': {
            'target_numbers': [5, 7, 10],
            'interactive': True,
        }
    }
)
print(f"Created/Updated: {activity1_2_1}")

# Create Module 2: Introduction to Addition
module2, _ = Module.objects.get_or_create(
    number=2,
    defaults={
        'title': 'Introduction to Addition',
        'description': 'Learn what addition means and how to add numbers together.',
        'grade_level': 'K-1',
        'order_index': 2,
        'icon': '➕',
        'color': '#EC4899',
        'estimated_duration_minutes': 60,
    }
)
print(f"Created/Updated: {module2}")

# Add Module 1 as prerequisite for Module 2
module2.prerequisites.add(module1)

# Create Lesson 2.1: What is Addition?
lesson2_1, _ = Lesson.objects.get_or_create(
    module=module2,
    order_index=1,
    defaults={
        'title': 'What is Addition?',
        'description': 'Understand addition as joining groups together.',
        'lesson_type': 'tutorial',
        'content': {
            'introduction': 'Addition means putting things together!',
            'objectives': ['Understand addition concept', 'Use + symbol']
        },
        'estimated_duration_minutes': 20,
    }
)
print(f"Created/Updated: {lesson2_1}")

# Create badges
badges_data = [
    {
        'name': 'Number Novice',
        'description': 'Complete your first lesson!',
        'badge_type': 'completion',
        'icon': '🌟',
        'color': '#FFD700',
        'criteria': {'lessons_completed': 1},
        'points_value': 50,
    },
    {
        'name': 'Perfect Score',
        'description': 'Get 100% on an activity!',
        'badge_type': 'accuracy',
        'icon': '💯',
        'color': '#22C55E',
        'criteria': {'score': 100},
        'points_value': 100,
    },
    {
        'name': 'Week Warrior',
        'description': 'Practice for 7 days in a row!',
        'badge_type': 'streak',
        'icon': '🔥',
        'color': '#EF4444',
        'criteria': {'days': 7},
        'points_value': 200,
    },
]

for badge_data in badges_data:
    badge, created = Badge.objects.get_or_create(
        name=badge_data['name'],
        defaults=badge_data
    )
    if created:
        print(f"Created badge: {badge.name}")

# Create rewards
rewards_data = [
    {
        'name': 'Star Sticker',
        'description': 'A shiny gold star sticker!',
        'reward_type': 'sticker',
        'image_url': '/images/stickers/star.png',
        'cost_points': 0,
    },
    {
        'name': 'Cool Sunglasses',
        'description': 'Make your avatar look cool!',
        'reward_type': 'avatar_item',
        'image_url': '/images/avatar/sunglasses.png',
        'cost_points': 100,
    },
]

for reward_data in rewards_data:
    reward, created = Reward.objects.get_or_create(
        name=reward_data['name'],
        defaults=reward_data
    )
    if created:
        print(f"Created reward: {reward.name}")

print("\nDatabase seeding completed successfully!")
print(f"Created {Module.objects.count()} modules")
print(f"Created {Lesson.objects.count()} lessons")
print(f"Created {Activity.objects.count()} activities")
print(f"Created {Question.objects.count()} questions")
print(f"Created {Badge.objects.count()} badges")
print(f"Created {Reward.objects.count()} rewards")

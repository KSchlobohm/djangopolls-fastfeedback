from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Question


class QuestionIndexTests(TestCase):
    def test_no_questions(self):
        response = self.client.get(reverse('polls:index'))

        self.assertContains(response, 'No polls are available.')
        self.assertQuerysetEqual(response.context['latest_question_list'], [])

    def test_only_future_questions(self):
        Question.objects.create(
            question_text='Future question',
            pub_date=timezone.now() + timedelta(days=1),
        )

        response = self.client.get(reverse('polls:index'))

        self.assertContains(response, 'No polls are available.')
        self.assertNotContains(response, 'Future question')

    def test_published_question_is_visible_but_future_question_is_not(self):
        Question.objects.create(
            question_text='Published question',
            pub_date=timezone.now() - timedelta(days=1),
        )
        Question.objects.create(
            question_text='Future question',
            pub_date=timezone.now() + timedelta(days=1),
        )

        response = self.client.get(reverse('polls:index'))

        self.assertContains(response, 'Published question')
        self.assertNotContains(response, 'Future question')

    def test_five_most_recent_questions_are_shown_newest_first(self):
        now = timezone.now()
        questions = [
            Question.objects.create(
                question_text='Question %s' % days,
                pub_date=now - timedelta(days=days),
            )
            for days in range(1, 7)
        ]

        response = self.client.get(reverse('polls:index'))

        self.assertEqual(
            list(response.context['latest_question_list']), questions[:5]
        )
        content = response.content.decode()
        positions = [content.index(question.question_text) for question in questions[:5]]
        self.assertEqual(positions, sorted(positions))
        self.assertNotContains(response, questions[5].question_text)

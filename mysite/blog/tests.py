from django.test import TestCase

from .models import Post

class PostCRUDTest(TestCase):
    def test_create(self):
        Post.objects.create(title='Заголовок', text='Текст')
        self.assertEqual(Post.objects.count(), 1)

    def test_read(self):
        post = Post.objects.create(title='Заголовок', text='Текст')
        found = Post.objects.get(id = post.id)
        self.assertEqual(found.title, 'Заголовок')

    def test_update(self):
        post = Post.objects.create(title='Старый', text='Текст')
        post.title = 'Новый'
        post.save()
        post.refresh_from_db()
        self.assertEqual(post.title, 'Новый')

    def test_delete(self):
        post = Post.objects.create(title='Заголовок', text='Текст')
        post.delete()
        self.assertEqual(Post.objects.count(), 0)
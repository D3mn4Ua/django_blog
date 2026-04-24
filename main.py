import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from blog.models import Post, Comments

# post = Post.objects.create(
#     title="Test",
#     description="Test",
# )

# post_update = Post.objects.get(id=1)
# post_update.title = "Hello"
# post_update.description = "Hello there"
# post_update.save()

# post_rel_comm = Post.objects.get(id=1)
# comments = Comments.objects.create(
#     description="Hello.",
#     creator_id=1,
#     related_to=post,
# )

# comment_update = Comment.objects.get(id=1)
# comment_update. = "Hello guys"
# post_update.save()

# post = Post.objects.filter(id=1).first()
# print(post.title)
# print(post.description)

# print("Коментарі:")
# for comment in post.comments.all():
#     print(comment.description)

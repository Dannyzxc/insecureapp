from blog.models import Post

Post.objects.create(
    title="2nd Post",
    content="This is my 2nd vulnerable blog post"
)



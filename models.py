class User:
    def __init__(self, name, email, password):
        self.name = name
        self.email = email
        self.password = password  # plaintext for demo, use hashing in production

    def to_dict(self):
        return {"name": self.name, "email": self.email, "password": self.password}


class Article:
    def __init__(self, title, content, author, image=None):
        self.title = title
        self.content = content
        self.author = author
        self.image = image  # filename of uploaded image

    def to_dict(self):
        return {
            "title": self.title,
            "content": self.content,
            "author": self.author,
            "image": self.image
        }

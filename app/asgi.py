from bootstrap.app import create_app

app = create_app()
app.asgi

__all__ = ["app"]

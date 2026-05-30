import reflex as rx

config = rx.Config(
    app_name="fastcalculator",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)
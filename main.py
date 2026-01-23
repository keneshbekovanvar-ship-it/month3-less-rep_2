import flet as ft
from config import APP_TITLE
from db.main_db import init_db, add_item, get_items, update_item

def main(page: ft.Page):
    page.title = APP_TITLE
    page.theme_mode = ft.ThemeMode.LIGHT

    init_db()

    items_column = ft.Column()
    filter_value = "all"

    def load_items():
        items_column.controls.clear()
        for item_id, name, bought in get_items(filter_value):
            checkbox = ft.Checkbox(
                label=name,
                value=bool(bought),
                on_change=lambda e, id=item_id: toggle_item(e, id)
            )
            items_column.controls.append(checkbox)
        page.update()

    def toggle_item(e, item_id):
        update_item(item_id, int(e.control.value))
        load_items()

    def add_new_item(e):
        if item_input.value.strip():
            add_item(item_input.value.strip())
            item_input.value = ""
            load_items()

    def change_filter(e):
        nonlocal filter_value
        filter_value = e.control.value
        load_items()

    item_input = ft.TextField(label="Новый товар", expand=True)
    add_button = ft.ElevatedButton("ADD", on_click=add_new_item)

    filter_dropdown = ft.Dropdown(
        value="all",
        options=[
            ft.dropdown.Option("all", "Все"),
            ft.dropdown.Option("bought", "Купленные"),
            ft.dropdown.Option("not_bought", "Некупленные"),
        ],
    )
    filter_dropdown.on_change = change_filter

    page.add(
        ft.Row([item_input, add_button]),
        filter_dropdown,
        items_column
    )

    load_items()

ft.app(target=main)

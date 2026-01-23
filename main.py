from db import main_db
import flet as ft


def main(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT
    page.title = "ToDo App"

    task_list = ft.Column(spacing=15)

   
    def view_task(task_id, task_text, done):
        done_checkbox = ft.Checkbox(value=bool(done))

        task_field = ft.TextField(
            value=task_text,
            read_only=True,
            expand=True
        )

        def toggle_done(e):
            main_db.mark_done(task_id, int(e.control.value))

        done_checkbox.on_change = toggle_done

        def enable_edit(_):
            task_field.read_only = not task_field.read_only
            page.update()

        def save_task(_):
            main_db.update_task(task_id, task_field.value)
            task_field.read_only = True
            page.update()

        def delete_task_ui(_):
            main_db.delete_task(task_id)
            task_list.controls.remove(task_row)
            page.update()

        edit_button = ft.IconButton(icon=ft.Icons.EDIT)
        save_button = ft.IconButton(icon=ft.Icons.SAVE)
        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE,
            icon_color=ft.Colors.RED
        )

        edit_button.on_click = enable_edit
        save_button.on_click = save_task
        delete_button.on_click = delete_task_ui

        task_row = ft.Row(
            [
                done_checkbox,
                task_field,
                edit_button,
                save_button,
                delete_button
            ],
            alignment=ft.MainAxisAlignment.START
        )

        return task_row

    
    def add_task_ui(_):
        if task_input.value.strip():
            task_text = task_input.value
            task_id = main_db.add_task(task_text)

            task_list.controls.append(
                view_task(task_id, task_text, 0)
            )

            task_input.value = ""
            page.update()

   
    def clear_done(_):
        main_db.clear_done_tasks()
        task_list.controls.clear()
        load_tasks()

    
    def load_tasks():
        for task_id, task_text, done in main_db.get_tasks():
            task_list.controls.append(
                view_task(task_id, task_text, done)
            )
        page.update()

    
    task_input = ft.TextField(
        label="Введите задание",
        expand=True,
        on_submit=add_task_ui
    )

    add_button = ft.IconButton(
        icon=ft.Icons.ADD,
        on_click=add_task_ui
    )

    clear_button = ft.Button(
        content=ft.Text("Очистить выполненные"),
    on_click=clear_done
    )


    page.add(
        ft.Row([task_input, add_button]),
        clear_button,
        task_list
    )

    load_tasks()


if __name__ == "__main__":
    main_db.init_db()
    ft.app(main)

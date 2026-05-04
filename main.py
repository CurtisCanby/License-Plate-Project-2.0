import flet as ft
import LicensePlateReader
import database as db
import base64
import ssl, certifi
# Setup
ssl._create_default_https_context = lambda: ssl.create_default_context(cafile=certifi.where())
file_list = []
db.create_table()

def main(page: ft.Page):
    # create database table
    db.create_table()
    # 1. Define your route handler FIRST
    def route_change(e):
        page.views.clear()

        if page.route == "/":
            page.views.append(build_main_view())

        elif page.route == "/gallery":
            page.views.append(build_gallery_view())

        page.update()

    # 2. Register the route handler
    page.on_route_change = route_change

    # 3. Navigate to the initial route
    page.go("/")

    page.title = "License Plate Recognition"
    page.bgcolor = "#0f0f1a"
    page.padding = ft.padding.all(16)

    # ------------------------------------------------------------
    # MAIN PAGE VIEW
    # ------------------------------------------------------------
    def build_main_view():
        # --- UI components created first so handlers can reference them ---
        file_count_text = ft.Text(
            "No files selected",
            color="#6b7280",
            size=13,
        )
        
        image_column = ft.Column(
            controls=[
                ft.Text(
                    "Image previews will appear here",
                    color="#374151",
                    italic=True,
                )
            ],
            spacing=10,
        )

        plate_text = ft.Text(
            "",
            size=20,
            weight=ft.FontWeight.BOLD,
            color="#a78bfa",
        )

        upload_container = ft.Container(
            content=ft.Column(
                [
                    ft.Icon(
                        ft.Icons.CLOUD_UPLOAD_OUTLINED,
                        size=40,
                        color="#4b3f8a",
                    ),
                    ft.ElevatedButton(
                        "Upload Pictures",
                        on_click=lambda e: on_upload(e),
                        color="white",
                        bgcolor="#1e1e35",
                    ),
                    file_count_text,
                    ft.Text(
                        "Accepted: PNG · JPG · WEBP",
                        size=11,
                        color="#374151",
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10,

            ),
            bgcolor="#12122a",
            border=ft.BorderSide(1, "#2d2460"),
            border_radius=14,
            padding=20,
        )

        def replace_image(e, file):
            # 3. Replace the content
            image_column.controls.clear()
            image_column.controls.append(
                ft.Image(
                    src=file,
                    width=500,
                )
            )
                
            page.update()

        def refresh(e):
            image_column.controls.clear()
            image_column.controls.append(
                ft.Column(
                controls=[
                    ft.Text(
                        "Image previews will appear here",
                        color="#374151",
                        italic=True,
                    )
                ],
                spacing=10,
                )
            )
            file_list.clear()
            plate_text.value = ""
            page.update()
        
        # --- Event handlers ---
        def on_detect(e):
            for file in file_list:
                replace_image(e, file)
                page.update()

                number, confidence = LicensePlateReader.detect_plate_number(file)

                if number and number.strip():
                    plate_text.value = f"Detected Plate: {number} | Confidence: {confidence:.2f}%"
                    db.insertBLOB(file, number, confidence)
                else:
                    plate_text.value = "No plate detected"

                page.update()

        detect_btn = ft.ElevatedButton(
            "Detect",
            on_click=on_detect,
            color="white",
            bgcolor="#7c3aed",
        )

        refresh_btn = ft.IconButton(
            icon=ft.Icons.REFRESH_ROUNDED,
            on_click=lambda e: refresh(e),
            icon_color="#a78bfa",
        )

        gallery_btn = ft.TextButton(
            "📷 Gallery",
            on_click=lambda e: page.go("/gallery"),
        )

        return ft.View(
            bgcolor="#13132a",
            route="/",
            scroll=ft.ScrollMode.AUTO,
            controls=[
                ft.Row(
                    [
                        ft.Container(
                            content=ft.Column(
                                controls=[
                                    # Top bar
                                    ft.Row(
                                        [
                                            gallery_btn,
                                            ft.Container(expand=True),
                                            refresh_btn,
                                        ]
                                    ),

                                    ft.Divider(height=1, color="#1e1e35"),

                                    ft.Text(
                                        "License Plate Recognition",
                                        size=30,
                                        weight=ft.FontWeight.BOLD,
                                        color="#e2e8f0",
                                    ),

                                    ft.Text(
                                        "Upload vehicle images and detect license plates automatically.",
                                        color="#6b7280",
                                        size=14,
                                    ),

                                    upload_container,
                                    image_column,
                                    plate_text,

                                    ft.Row(
                                        [detect_btn],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                    ),
                                ],
                                spacing=20,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                scroll=ft.ScrollMode.AUTO,
                            ),
                            padding=24,
                            bgcolor="#13132a",
                            border_radius=18,
                            border=ft.BorderSide(1, "#1e1e3f"),
                            width=800,
                        )
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                )
            ],
        )

    # ------------------------------------------------------------
    # GALLERY PAGE VIEW
    # ------------------------------------------------------------
    def build_gallery_view():
        data = db.getData()
        print(len(data))
        return ft.View(
            bgcolor="#13132a",
            route="/gallery",
            controls=[
                ft.Column(
                    [
                        ft.Row(
                            [
                                ft.TextButton("⬅ Back", on_click=lambda e: page.go("/")),
                                ft.Text(
                                    "Gallery",
                                    size=28,
                                    weight=ft.FontWeight.BOLD,
                                    color="#e2e8f0",
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.START,
                        ),

                        ft.Divider(height=1, color="#1e1e35"),

                        ft.Text(
                            "Saved images will appear here.",
                            color="#6b7280",
                            size=16,
                        ),

                        # Placeholder gallery grid
                        ft.GridView(
                            expand=True,
                            runs_count=3,
                            max_extent=200,
                            child_aspect_ratio=1.0,
                            spacing=50,
                            run_spacing=10,
                            controls=[
                                # ft.Container(
                                #     bgcolor="#12122a",
                                #     border_radius=10,
                                #     image=ft.DecorationImage(src_base64=base64.b64encode(d[1]).decode("utf-8"), fit=ft.ImageFit.CONTAIN),
                                #     content=ft.Text(f"""Number: {d[2]}\nDate Uploaded: {d[3]}\nConfidence: {d[4]}""", color="#6b7280"),
                                    
                                # )
                                ft.Column(
                                    controls=[
                                        ft.Image(
                                            src_base64=base64.b64encode(d[1]).decode("utf-8"), 
                                            fit=ft.ImageFit.CONTAIN
                                            ),
                                        ft.Text(f"""Number: {d[2]}\nDate Uploaded: {d[3]}\nConfidence: {d[4]:.2f}""", 
                                                color="#6b7280"
                                                ),
                                    ]
                                )
                                
                                #ft.Image(src_base64=base64.b64encode(d[1]).decode("utf-8"), fit=ft.ImageFit.CONTAIN)
                                for d in data
                            ],
                        ),
                    ],
                    spacing=20,
                    expand=True,
                )
            ],
        )

    # ------------------------------------------------------------
    # UPLOAD HANDLER
    # ------------------------------------------------------------
    
    def dialogpicker(e:ft.FilePickerUploadEvent):
        # e.files is a list of files
        if e.files is None: return
        file_list.clear()

        for x in e.files:
            #do_something
            # x.name to get the name of the file
            # x.path to get the path of the file
            file_list.append(x.path)
            print(x)
            

        pass
    
    pick = ft.FilePicker(on_result=dialogpicker)
    page.overlay.append(pick)

    def on_upload(e):
        pick.pick_files(allow_multiple=True)

    # ------------------------------------------------------------
    # INITIAL PAGE LOAD
    # ------------------------------------------------------------
    page.views.append(build_main_view())
    page.update()


# ft.run(main)
ft.app(target=main)
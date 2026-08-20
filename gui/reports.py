import customtkinter as ctk
from tkinter import ttk

from db_manager import Database


class ReportsFrame(ctk.CTkFrame):

    def __init__(self, master, user):

        super().__init__(master)

        self.user = user
        self.db = Database()

        self.role = str(user[4]).lower()
        self.campus_id = user[5]

        # =========================================================
        # MAIN CONTAINER
        # =========================================================

        self.main = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.main.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        # =========================================================
        # HEADER
        # =========================================================

        header = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            pady=(0, 15)
        )

        title_frame = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        title_frame.pack(
            side="left"
        )

        ctk.CTkLabel(
            title_frame,
            text="Reports",
            font=("Arial", 30, "bold")
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            title_frame,
            text=(
                "Monitor bookings, resources and campus "
                "performance."
            ),
            font=("Arial", 13)
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

        # Refresh button

        ctk.CTkButton(
            header,
            text="↻  Refresh Reports",
            width=150,
            height=38,
            corner_radius=8,
            command=self.load_reports
        ).pack(
            side="right",
            pady=5
        )

        # =========================================================
        # SUMMARY CARDS
        # =========================================================

        cards_frame = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        cards_frame.pack(
            fill="x",
            pady=(0, 20)
        )

        cards_frame.grid_columnconfigure(
            0,
            weight=1
        )

        cards_frame.grid_columnconfigure(
            1,
            weight=1
        )

        cards_frame.grid_columnconfigure(
            2,
            weight=1
        )

        cards_frame.grid_columnconfigure(
            3,
            weight=1
        )

        self.total_bookings_label = self.create_card(
            cards_frame,
            "TOTAL BOOKINGS",
            "0",
            0
        )

        self.total_resources_label = self.create_card(
            cards_frame,
            "TOTAL RESOURCES",
            "0",
            1
        )

        self.available_label = self.create_card(
            cards_frame,
            "AVAILABLE",
            "0",
            2
        )

        self.avg_duration_label = self.create_card(
            cards_frame,
            "AVG. DURATION",
            "0 hrs",
            3
        )

        # =========================================================
        # REPORT SECTION
        # =========================================================

        report_container = ctk.CTkFrame(
            self.main,
            corner_radius=12
        )

        report_container.pack(
            fill="both",
            expand=True
        )

        # =========================================================
        # SECTION HEADER
        # =========================================================

        section_header = ctk.CTkFrame(
            report_container,
            fg_color="transparent"
        )

        section_header.pack(
            fill="x",
            padx=20,
            pady=(18, 10)
        )

        ctk.CTkLabel(
            section_header,
            text="Campus Usage Report",
            font=("Arial", 20, "bold")
        ).pack(
            side="left"
        )

        if self.role == "campus administrator":

            ctk.CTkLabel(
                section_header,
                text="Your Campus",
                font=("Arial", 12)
            ).pack(
                side="right"
            )

        else:

            ctk.CTkLabel(
                section_header,
                text="All Campuses",
                font=("Arial", 12)
            ).pack(
                side="right"
            )

        # =========================================================
        # TABLE FRAME
        # =========================================================

        table_frame = ctk.CTkFrame(
            report_container,
            fg_color="transparent"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        columns = (
            "Campus",
            "Bookings",
            "Resources",
            "Available",
            "Approved",
            "Pending"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=14
        )

        widths = {
            "Campus": 220,
            "Bookings": 120,
            "Resources": 120,
            "Available": 120,
            "Approved": 120,
            "Pending": 120
        }

        for column in columns:

            self.table.heading(
                column,
                text=column
            )

            self.table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        # =========================================================
        # SCROLLBAR
        # =========================================================

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        # =========================================================
        # TABLE DOUBLE CLICK
        # =========================================================

        self.table.bind(
            "<Double-1>",
            self.on_row_double_click
        )

        # =========================================================
        # LOAD DATA
        # =========================================================

        self.load_reports()

    # =========================================================
    # SUMMARY CARD
    # =========================================================

    def create_card(
        self,
        parent,
        title,
        value,
        column
    ):

        card = ctk.CTkFrame(
            parent,
            corner_radius=12,
            height=105
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=6
        )

        card.grid_propagate(False)

        # Small title

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 11, "bold")
        ).pack(
            anchor="w",
            padx=18,
            pady=(16, 2)
        )

        # Main number

        label = ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 26, "bold")
        )

        label.pack(
            anchor="w",
            padx=18
        )

        return label

    # =========================================================
    # LOAD REPORTS
    # =========================================================

    def load_reports(self):

        # ---------------------------------------------------------
        # CLEAR TABLE
        # ---------------------------------------------------------

        for item in self.table.get_children():
            self.table.delete(item)

        # =========================================================
        # CAMPUS FILTER
        # =========================================================

        if self.role == "campus administrator":

            campus_filter = """
                WHERE c.id=?
            """

            params = (
                self.campus_id,
            )

        else:

            campus_filter = ""
            params = ()

        # =========================================================
        # TOTAL BOOKINGS
        # =========================================================

        total_bookings = self.db.fetchone(
            f"""
            SELECT COUNT(*)

            FROM bookings b

            JOIN resources r
                ON b.resource_id = r.id

            JOIN campuses c
                ON r.campus_id = c.id

            {campus_filter}
            """,
            params
        )[0]

        # =========================================================
        # TOTAL RESOURCES
        # =========================================================

        total_resources = self.db.fetchone(
            f"""
            SELECT COUNT(*)

            FROM resources r

            JOIN campuses c
                ON r.campus_id = c.id

            {campus_filter}
            """,
            params
        )[0]

        # =========================================================
        # AVAILABLE RESOURCES
        # =========================================================

        if self.role == "campus administrator":

            available_params = (
                self.campus_id,
            )

            available_query = """
                SELECT COUNT(*)

                FROM resources r

                JOIN campuses c
                    ON r.campus_id = c.id

                WHERE
                    r.status='Available'
                    AND c.id=?
            """

        else:

            available_params = ()

            available_query = """
                SELECT COUNT(*)

                FROM resources r

                WHERE r.status='Available'
            """

        available = self.db.fetchone(
            available_query,
            available_params
        )[0]

        # =========================================================
        # AVERAGE BOOKING DURATION
        # =========================================================

        if self.role == "campus administrator":

            duration_params = (
                self.campus_id,
            )

            duration_filter = """
                AND r.campus_id=?
            """

        else:

            duration_params = ()

            duration_filter = ""

        avg_duration = self.db.fetchone(
            f"""
            SELECT AVG(

                (
                    CAST(
                        substr(b.end_time, 1, 2)
                        AS INTEGER
                    ) * 60

                    +

                    CAST(
                        substr(b.end_time, 4, 2)
                        AS INTEGER
                    )
                )

                -

                (
                    CAST(
                        substr(b.start_time, 1, 2)
                        AS INTEGER
                    ) * 60

                    +

                    CAST(
                        substr(b.start_time, 4, 2)
                        AS INTEGER
                    )
                )

            )

            FROM bookings b

            JOIN resources r
                ON b.resource_id = r.id

            WHERE
                b.status != 'Cancelled'

                {duration_filter}
            """,
            duration_params
        )[0]

        if avg_duration is None:
            avg_duration = 0

        avg_hours = round(
            avg_duration / 60,
            2
        )

        # =========================================================
        # UPDATE SUMMARY CARDS
        # =========================================================

        self.total_bookings_label.configure(
            text=str(total_bookings)
        )

        self.total_resources_label.configure(
            text=str(total_resources)
        )

        self.available_label.configure(
            text=str(available)
        )

        self.avg_duration_label.configure(
            text=f"{avg_hours} hrs"
        )

        # =========================================================
        # CAMPUS REPORT
        # =========================================================

        if self.role == "campus administrator":

            campus_filter = """
                WHERE c.id=?
            """

            campus_params = (
                self.campus_id,
            )

        else:

            campus_filter = ""
            campus_params = ()

        campuses = self.db.fetchall(
            f"""
            SELECT

                c.name,

                (
                    SELECT COUNT(*)

                    FROM bookings b

                    JOIN resources r
                        ON b.resource_id = r.id

                    WHERE r.campus_id = c.id
                ) AS bookings,

                (
                    SELECT COUNT(*)

                    FROM resources r

                    WHERE r.campus_id = c.id
                ) AS resources,

                (
                    SELECT COUNT(*)

                    FROM resources r

                    WHERE
                        r.campus_id = c.id

                        AND r.status='Available'
                ) AS available,

                (
                    SELECT COUNT(*)

                    FROM bookings b

                    JOIN resources r
                        ON b.resource_id = r.id

                    WHERE
                        r.campus_id = c.id

                        AND b.status='Approved'
                ) AS approved,

                (
                    SELECT COUNT(*)

                    FROM bookings b

                    JOIN resources r
                        ON b.resource_id = r.id

                    WHERE
                        r.campus_id = c.id

                        AND b.status='Pending'
                ) AS pending

            FROM campuses c

            {campus_filter}

            ORDER BY c.name
            """,
            campus_params
        )

        # =========================================================
        # INSERT TABLE DATA
        # =========================================================

        for row in campuses:

            self.table.insert(
                "",
                "end",
                values=row
            )

    # =========================================================
    # DOUBLE CLICK
    # =========================================================

    def on_row_double_click(self, event):

        selected = self.table.selection()

        if not selected:
            return

        values = self.table.item(
            selected[0],
            "values"
        )

        if not values:
            return

        campus = values[0]

        print(
            f"Report selected: {campus}"
        )
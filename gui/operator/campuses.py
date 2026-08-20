import customtkinter as ctk
from tkinter import ttk
from CTkMessagebox import CTkMessagebox

from db_manager import Database


class CampusFrame(ctk.CTkFrame):

    def __init__(self, master, user):

        super().__init__(
            master,
            fg_color="#F5F7FA"
        )

        self.user = user
        self.db = Database()

        self.build_interface()
        self.load_campuses()

    # ============================================================
    # MAIN INTERFACE
    # ============================================================

    def build_interface(self):

        # --------------------------------------------------------
        # HEADER
        # --------------------------------------------------------

        header = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=0,
            height=90
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)

        title_frame = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        title_frame.pack(
            side="left",
            padx=30,
            pady=15
        )

        ctk.CTkLabel(
            title_frame,
            text="Campus Management",
            font=("Arial", 26, "bold"),
            text_color="#1F2937"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            title_frame,
            text="Manage campuses and monitor campus activity",
            font=("Arial", 13),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

        # --------------------------------------------------------
        # CONTENT
        # --------------------------------------------------------

        content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=25
        )

        # --------------------------------------------------------
        # TOP ACTION PANEL
        # --------------------------------------------------------

        action_panel = ctk.CTkFrame(
            content,
            fg_color="white",
            corner_radius=12
        )

        action_panel.pack(
            fill="x",
            pady=(0, 20)
        )

        # Add campus section

        add_frame = ctk.CTkFrame(
            action_panel,
            fg_color="transparent"
        )

        add_frame.pack(
            side="left",
            padx=20,
            pady=18
        )

        ctk.CTkLabel(
            add_frame,
            text="Add New Campus",
            font=("Arial", 12, "bold"),
            text_color="#374151"
        ).pack(
            anchor="w",
            pady=(0, 6)
        )

        input_row = ctk.CTkFrame(
            add_frame,
            fg_color="transparent"
        )

        input_row.pack()

        self.name_entry = ctk.CTkEntry(
            input_row,
            width=280,
            height=38,
            placeholder_text="Enter campus name"
        )

        self.name_entry.pack(
            side="left",
            padx=(0, 10)
        )

        ctk.CTkButton(
            input_row,
            text="+ Add Campus",
            width=125,
            height=38,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=("Arial", 11, "bold"),
            command=self.add_campus
        ).pack(
            side="left"
        )

        # Right actions

        ctk.CTkButton(
            action_panel,
            text="⟳  Refresh",
            width=110,
            height=38,
            corner_radius=8,
            fg_color="#6B7280",
            hover_color="#4B5563",
            font=("Arial", 11, "bold"),
            command=self.load_campuses
        ).pack(
            side="right",
            padx=(10, 20)
        )

        ctk.CTkButton(
            action_panel,
            text="Delete Selected",
            width=135,
            height=38,
            corner_radius=8,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            font=("Arial", 11, "bold"),
            command=self.delete_campus
        ).pack(
            side="right",
            padx=10
        )

        # --------------------------------------------------------
        # TABLE CARD
        # --------------------------------------------------------

        table_card = ctk.CTkFrame(
            content,
            fg_color="white",
            corner_radius=12
        )

        table_card.pack(
            fill="both",
            expand=True
        )

        # Table heading

        table_header = ctk.CTkFrame(
            table_card,
            fg_color="transparent",
            height=55
        )

        table_header.pack(
            fill="x",
            padx=20,
            pady=(10, 0)
        )

        table_header.pack_propagate(False)

        ctk.CTkLabel(
            table_header,
            text="Campus Overview",
            font=("Arial", 17, "bold"),
            text_color="#1F2937"
        ).pack(
            side="left",
            pady=10
        )

        self.record_count_label = ctk.CTkLabel(
            table_header,
            text="0 campuses",
            font=("Arial", 11),
            text_color="#9CA3AF"
        )

        self.record_count_label.pack(
            side="right",
            pady=10
        )

        # --------------------------------------------------------
        # TREEVIEW STYLE
        # --------------------------------------------------------

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Treeview",
            background="white",
            foreground="#374151",
            rowheight=44,
            fieldbackground="white",
            font=("Arial", 10),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#F3F4F6",
            foreground="#374151",
            font=("Arial", 10, "bold"),
            relief="flat",
            padding=8
        )

        style.map(
            "Treeview",
            background=[
                ("selected", "#DBEAFE")
            ],
            foreground=[
                ("selected", "#1E3A8A")
            ]
        )

        # --------------------------------------------------------
        # TABLE
        # --------------------------------------------------------

        table_frame = ctk.CTkFrame(
            table_card,
            fg_color="transparent"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        columns = (
            "ID",
            "Campus Name",
            "Resources",
            "Users",
            "Bookings"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        widths = {
            "ID": 70,
            "Campus Name": 250,
            "Resources": 150,
            "Users": 150,
            "Bookings": 150
        }

        for column in columns:

            self.table.heading(
                column,
                text=column
            )

            self.table.column(
                column,
                width=widths[column],
                minwidth=70,
                anchor="center"
            )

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

    # ============================================================
    # LOAD CAMPUSES
    # ============================================================

    def load_campuses(self):

        for item in self.table.get_children():
            self.table.delete(item)

        campuses = self.db.fetchall("""
            SELECT
                c.id,
                c.name,

                (
                    SELECT COUNT(*)
                    FROM resources r
                    WHERE r.campus_id = c.id
                ) AS resources,

                (
                    SELECT COUNT(*)
                    FROM users u
                    WHERE u.campus_id = c.id
                ) AS users,

                (
                    SELECT COUNT(*)
                    FROM bookings b
                    JOIN resources r2
                        ON b.resource_id = r2.id
                    WHERE r2.campus_id = c.id
                ) AS bookings

            FROM campuses c

            ORDER BY c.name
        """)

        for campus in campuses:

            item = self.table.insert(
                "",
                "end",
                values=campus
            )

            # Highlight campuses that contain activity

            if campus[2] > 0 or campus[3] > 0 or campus[4] > 0:

                self.table.item(
                    item,
                    tags=("active",)
                )

        self.table.tag_configure(
            "active",
            foreground="#374151"
        )

        self.record_count_label.configure(
            text=f"{len(campuses)} campuses"
        )

    # ============================================================
    # ADD CAMPUS
    # ============================================================

    def add_campus(self):

        name = self.name_entry.get().strip()

        if not name:

            CTkMessagebox(
                title="Validation Error",
                message="Campus name is required.",
                icon="warning"
            )

            return

        existing = self.db.fetchone("""
            SELECT id
            FROM campuses
            WHERE LOWER(name)=LOWER(?)
        """, (name,))

        if existing:

            CTkMessagebox(
                title="Duplicate Campus",
                message="This campus already exists.",
                icon="warning"
            )

            return

        self.db.execute("""
            INSERT INTO campuses(name)
            VALUES(?)
        """, (name,))

        self.name_entry.delete(
            0,
            "end"
        )

        self.load_campuses()

        CTkMessagebox(
            title="Success",
            message="Campus added successfully.",
            icon="check"
        )

    # ============================================================
    # DELETE CAMPUS
    # ============================================================

    def delete_campus(self):

        selected = self.table.selection()

        if not selected:

            CTkMessagebox(
                title="No Selection",
                message="Please select a campus.",
                icon="warning"
            )

            return

        values = self.table.item(
            selected[0]
        )["values"]

        campus_id = values[0]

        resource_count = int(values[2])
        user_count = int(values[3])
        booking_count = int(values[4])

        if resource_count > 0:

            CTkMessagebox(
                title="Cannot Delete Campus",
                message=(
                    "This campus has resources assigned to it.\n\n"
                    "Remove or reassign the resources first."
                ),
                icon="warning"
            )

            return

        if user_count > 0:

            CTkMessagebox(
                title="Cannot Delete Campus",
                message=(
                    "This campus has users assigned to it.\n\n"
                    "Reassign the users first."
                ),
                icon="warning"
            )

            return

        if booking_count > 0:

            CTkMessagebox(
                title="Cannot Delete Campus",
                message=(
                    "This campus has booking records and "
                    "cannot be deleted."
                ),
                icon="warning"
            )

            return

        answer = CTkMessagebox(
            title="Delete Campus",
            message=(
                f"Are you sure you want to delete "
                f"'{values[1]}'?"
            ),
            icon="question",
            option_1="Cancel",
            option_2="Delete"
        )

        if answer.get() != "Delete":
            return

        self.db.execute("""
            DELETE FROM campuses
            WHERE id=?
        """, (campus_id,))

        self.load_campuses()

        CTkMessagebox(
            title="Success",
            message="Campus deleted successfully.",
            icon="check"
        )
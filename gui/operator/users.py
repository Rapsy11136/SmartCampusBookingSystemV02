import customtkinter as ctk
from tkinter import ttk
from CTkMessagebox import CTkMessagebox

from db_manager import Database


class UserFrame(ctk.CTkFrame):

    def __init__(self, master, user):

        super().__init__(
            master,
            fg_color="#F5F7FA"
        )

        self.user = user
        self.db = Database()

        self.build_interface()
        self.load_users()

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
            text="User Management",
            font=("Arial", 26, "bold"),
            text_color="#1F2937"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            title_frame,
            text="Manage registered users and campus assignments",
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
        # STATISTICS
        # --------------------------------------------------------

        stats_frame = ctk.CTkFrame(
            content,
            fg_color="transparent"
        )

        stats_frame.pack(
            fill="x",
            pady=(0, 20)
        )

        self.total_card = self.create_stat_card(
            stats_frame,
            "Total Users",
            "0"
        )

        self.total_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        self.lecturer_card = self.create_stat_card(
            stats_frame,
            "Lecturers",
            "0"
        )

        self.lecturer_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10
        )

        self.admin_card = self.create_stat_card(
            stats_frame,
            "Administrators",
            "0"
        )

        self.admin_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10
        )

        self.operator_card = self.create_stat_card(
            stats_frame,
            "Operators",
            "0"
        )

        self.operator_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(10, 0)
        )

        # --------------------------------------------------------
        # TOOLBAR
        # --------------------------------------------------------

        toolbar = ctk.CTkFrame(
            content,
            fg_color="white",
            corner_radius=12
        )

        toolbar.pack(
            fill="x",
            pady=(0, 15)
        )

        # Search

        search_frame = ctk.CTkFrame(
            toolbar,
            fg_color="transparent"
        )

        search_frame.pack(
            side="left",
            padx=15,
            pady=15
        )

        ctk.CTkLabel(
            search_frame,
            text="Search Users",
            font=("Arial", 12, "bold"),
            text_color="#374151"
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        self.search_entry = ctk.CTkEntry(
            search_frame,
            width=280,
            height=38,
            placeholder_text="Name, email, role or campus..."
        )

        self.search_entry.pack()

        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_users()
        )

        # Search button

        ctk.CTkButton(
            toolbar,
            text="Search",
            width=100,
            height=38,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=("Arial", 11, "bold"),
            command=self.search_users
        ).pack(
            side="left",
            padx=5,
            pady=15
        )

        # Refresh

        ctk.CTkButton(
            toolbar,
            text="⟳  Refresh",
            width=110,
            height=38,
            corner_radius=8,
            fg_color="#6B7280",
            hover_color="#4B5563",
            font=("Arial", 11, "bold"),
            command=self.load_users
        ).pack(
            side="left",
            padx=5,
            pady=15
        )

        # Delete

        ctk.CTkButton(
            toolbar,
            text="Delete User",
            width=120,
            height=38,
            corner_radius=8,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            font=("Arial", 11, "bold"),
            command=self.delete_user
        ).pack(
            side="right",
            padx=20,
            pady=15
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
            text="Registered Users",
            font=("Arial", 17, "bold"),
            text_color="#1F2937"
        ).pack(
            side="left",
            pady=10
        )

        self.record_count_label = ctk.CTkLabel(
            table_header,
            text="0 users",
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
            "Full Name",
            "Email",
            "Role",
            "Campus"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        widths = {
            "ID": 70,
            "Full Name": 190,
            "Email": 250,
            "Role": 190,
            "Campus": 180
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

        scrollbar_y = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        scrollbar_x = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.table.xview
        )

        self.table.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.table.pack(
            side="top",
            fill="both",
            expand=True
        )

        scrollbar_y.pack(
            side="right",
            fill="y"
        )

        scrollbar_x.pack(
            side="bottom",
            fill="x"
        )

    # ============================================================
    # STAT CARD
    # ============================================================

    def create_stat_card(
        self,
        parent,
        title,
        value
    ):

        card = ctk.CTkFrame(
            parent,
            fg_color="white",
            corner_radius=12,
            height=85
        )

        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 11),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            padx=18,
            pady=(13, 0)
        )

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 22, "bold"),
            text_color="#111827"
        )

        value_label.pack(
            anchor="w",
            padx=18,
            pady=(2, 8)
        )

        card.value_label = value_label

        return card

    # ============================================================
    # LOAD USERS
    # ============================================================

    def load_users(self):

        self.search_entry.delete(
            0,
            "end"
        )

        self.refresh_table()

    # ============================================================
    # SEARCH USERS
    # ============================================================

    def search_users(self):

        keyword = (
            self.search_entry
            .get()
            .strip()
        )

        self.refresh_table(
            keyword
        )

    # ============================================================
    # REFRESH TABLE
    # ============================================================

    def refresh_table(
        self,
        keyword=""
    ):

        for item in self.table.get_children():
            self.table.delete(item)

        search_keyword = f"%{keyword}%"

        users = self.db.fetchall("""
            SELECT
                users.id,
                users.fullname,
                users.email,
                users.role,
                COALESCE(
                    campuses.name,
                    'Not Assigned'
                )

            FROM users

            LEFT JOIN campuses
                ON users.campus_id = campuses.id

            WHERE
                users.fullname LIKE ?
                OR users.email LIKE ?
                OR users.role LIKE ?
                OR COALESCE(
                    campuses.name,
                    ''
                ) LIKE ?

            ORDER BY users.fullname
        """, (
            search_keyword,
            search_keyword,
            search_keyword,
            search_keyword
        ))

        for user in users:

            item = self.table.insert(
                "",
                "end",
                values=user
            )

            role = str(
                user[3]
            ).lower()

            if "lecturer" in role:

                self.table.item(
                    item,
                    tags=("lecturer",)
                )

            elif "administrator" in role:

                self.table.item(
                    item,
                    tags=("administrator",)
                )

            elif "operator" in role:

                self.table.item(
                    item,
                    tags=("operator",)
                )

        self.table.tag_configure(
            "lecturer",
            foreground="#2563EB"
        )

        self.table.tag_configure(
            "administrator",
            foreground="#7C3AED"
        )

        self.table.tag_configure(
            "operator",
            foreground="#059669"
        )

        self.update_statistics()

        self.record_count_label.configure(
            text=f"{len(users)} users"
        )

    # ============================================================
    # STATISTICS
    # ============================================================

    def update_statistics(self):

        result = self.db.fetchall("""
            SELECT role, COUNT(*)
            FROM users
            GROUP BY role
        """)

        total = 0
        lecturers = 0
        administrators = 0
        operators = 0

        for role, count in result:

            total += count

            role_name = str(
                role
            ).lower()

            if "lecturer" in role_name:

                lecturers += count

            elif "administrator" in role_name:

                administrators += count

            elif "operator" in role_name:

                operators += count

        self.total_card.value_label.configure(
            text=str(total)
        )

        self.lecturer_card.value_label.configure(
            text=str(lecturers)
        )

        self.admin_card.value_label.configure(
            text=str(administrators)
        )

        self.operator_card.value_label.configure(
            text=str(operators)
        )

    # ============================================================
    # DELETE USER
    # ============================================================

    def delete_user(self):

        selected = self.table.selection()

        if not selected:

            CTkMessagebox(
                title="No Selection",
                message="Please select a user.",
                icon="warning"
            )

            return

        values = self.table.item(
            selected[0]
        )["values"]

        user_id = values[0]
        user_name = values[1]

        # --------------------------------------------------------
        # PREVENT SELF DELETE
        # --------------------------------------------------------

        if user_id == self.user[0]:

            CTkMessagebox(
                title="Not Allowed",
                message="You cannot delete your own account.",
                icon="warning"
            )

            return

        # --------------------------------------------------------
        # CONFIRM DELETE
        # --------------------------------------------------------

        answer = CTkMessagebox(
            title="Delete User",
            message=(
                f"Are you sure you want to delete "
                f"'{user_name}'?"
            ),
            icon="question",
            option_1="Cancel",
            option_2="Delete"
        )

        if answer.get() != "Delete":
            return

        # --------------------------------------------------------
        # DELETE
        # --------------------------------------------------------

        try:

            self.db.execute("""
                DELETE FROM users
                WHERE id=?
            """, (user_id,))

        except Exception as e:

            CTkMessagebox(
                title="Delete Failed",
                message=(
                    "The user could not be deleted.\n\n"
                    f"Reason: {e}"
                ),
                icon="warning"
            )

            return

        self.refresh_table()

        CTkMessagebox(
            title="Success",
            message="User deleted successfully.",
            icon="check"
        )
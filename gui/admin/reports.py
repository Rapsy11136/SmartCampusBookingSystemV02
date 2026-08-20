import customtkinter as ctk
from tkinter import ttk

from services.report_service import ReportService


class ReportsFrame(ctk.CTkFrame):

    def __init__(self, master, user):

        super().__init__(
            master,
            fg_color="#F5F7FA"
        )

        self.user = user
        self.service = ReportService()

        self.all_bookings = []

        self.build_interface()
        self.load_report()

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
            text="Reports",
            font=("Arial", 26, "bold"),
            text_color="#1F2937"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            title_frame,
            text="Monitor booking activity and system performance",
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
            "Total Bookings",
            "0"
        )

        self.total_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        self.pending_card = self.create_stat_card(
            stats_frame,
            "Pending",
            "0"
        )

        self.pending_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10
        )

        self.approved_card = self.create_stat_card(
            stats_frame,
            "Approved",
            "0"
        )

        self.approved_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10
        )

        self.rejected_card = self.create_stat_card(
            stats_frame,
            "Rejected",
            "0"
        )

        self.rejected_card.pack(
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
            text="Search",
            font=("Arial", 12, "bold"),
            text_color="#374151"
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        self.search_entry = ctk.CTkEntry(
            search_frame,
            width=260,
            height=38,
            placeholder_text="Search bookings..."
        )

        self.search_entry.pack()

        self.search_entry.bind(
            "<KeyRelease>",
            self.search_bookings
        )

        # Status filter
        filter_frame = ctk.CTkFrame(
            toolbar,
            fg_color="transparent"
        )

        filter_frame.pack(
            side="left",
            padx=10,
            pady=15
        )

        ctk.CTkLabel(
            filter_frame,
            text="Status",
            font=("Arial", 12, "bold"),
            text_color="#374151"
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        self.status_filter = ctk.CTkComboBox(
            filter_frame,
            width=160,
            height=38,
            values=[
                "All",
                "Pending",
                "Approved",
                "Rejected"
            ],
            command=self.filter_bookings
        )

        self.status_filter.set(
            "All"
        )

        self.status_filter.pack()

        # Refresh
        ctk.CTkButton(
            toolbar,
            text="⟳  Refresh",
            width=110,
            height=38,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=("Arial", 12, "bold"),
            command=self.load_report
        ).pack(
            side="left",
            padx=10,
            pady=15
        )

        # --------------------------------------------------------
        # TABLE CONTAINER
        # --------------------------------------------------------

        table_container = ctk.CTkFrame(
            content,
            fg_color="white",
            corner_radius=12
        )

        table_container.pack(
            fill="both",
            expand=True
        )

        table_header = ctk.CTkFrame(
            table_container,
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
            text="Booking Report",
            font=("Arial", 17, "bold"),
            text_color="#1F2937"
        ).pack(
            side="left",
            pady=10
        )

        self.record_count_label = ctk.CTkLabel(
            table_header,
            text="0 records",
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
            rowheight=42,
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
            table_container,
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
            "Lecturer",
            "Campus",
            "Resource",
            "Date",
            "Status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        widths = {
            "ID": 70,
            "Lecturer": 180,
            "Campus": 170,
            "Resource": 200,
            "Date": 130,
            "Status": 120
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
    # LOAD REPORT
    # ============================================================

    def load_report(self):

        try:

            stats = self.service.get_statistics()

            self.total_card.value_label.configure(
                text=str(stats["total"])
            )

            self.pending_card.value_label.configure(
                text=str(stats["pending"])
            )

            self.approved_card.value_label.configure(
                text=str(stats["approved"])
            )

            self.rejected_card.value_label.configure(
                text=str(stats["rejected"])
            )

            self.all_bookings = (
                self.service.get_all_bookings()
            )

            self.display_bookings(
                self.all_bookings
            )

        except Exception as e:

            print(
                "Reports error:",
                e
            )

            self.all_bookings = []

            self.display_bookings([])

    # ============================================================
    # DISPLAY BOOKINGS
    # ============================================================

    def display_bookings(
        self,
        bookings
    ):

        for row in self.table.get_children():
            self.table.delete(row)

        for booking in bookings:

            item = self.table.insert(
                "",
                "end",
                values=booking
            )

            # Status is the final column
            status = str(
                booking[-1]
            ).lower()

            if status == "pending":

                self.table.item(
                    item,
                    tags=("pending",)
                )

            elif status == "approved":

                self.table.item(
                    item,
                    tags=("approved",)
                )

            elif status == "rejected":

                self.table.item(
                    item,
                    tags=("rejected",)
                )

        self.table.tag_configure(
            "pending",
            foreground="#B45309"
        )

        self.table.tag_configure(
            "approved",
            foreground="#15803D"
        )

        self.table.tag_configure(
            "rejected",
            foreground="#DC2626"
        )

        self.record_count_label.configure(
            text=f"{len(bookings)} records"
        )

    # ============================================================
    # SEARCH
    # ============================================================

    def search_bookings(
        self,
        event=None
    ):

        keyword = (
            self.search_entry
            .get()
            .strip()
            .lower()
        )

        selected_status = (
            self.status_filter.get()
        )

        results = self.all_bookings

        # Status filter
        if selected_status != "All":

            results = [
                booking
                for booking in results
                if str(booking[-1]).lower()
                == selected_status.lower()
            ]

        # Search
        if keyword:

            filtered = []

            for booking in results:

                searchable = " ".join(
                    str(value).lower()
                    for value in booking
                )

                if keyword in searchable:

                    filtered.append(
                        booking
                    )

            results = filtered

        self.display_bookings(
            results
        )

    # ============================================================
    # FILTER
    # ============================================================

    def filter_bookings(
        self,
        selected=None
    ):

        if selected is None:

            selected = (
                self.status_filter.get()
            )

        keyword = (
            self.search_entry
            .get()
            .strip()
            .lower()
        )

        results = self.all_bookings

        # Status
        if selected != "All":

            results = [
                booking
                for booking in results
                if str(booking[-1]).lower()
                == selected.lower()
            ]

        # Search
        if keyword:

            results = [
                booking
                for booking in results
                if keyword
                in " ".join(
                    str(value).lower()
                    for value in booking
                )
            ]

        self.display_bookings(
            results
        )
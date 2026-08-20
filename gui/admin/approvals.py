import customtkinter as ctk
from tkinter import ttk
from CTkMessagebox import CTkMessagebox

from services.booking_service import BookingService


class ApprovalFrame(ctk.CTkFrame):

    def __init__(self, master, user):

        super().__init__(
            master,
            fg_color="#F5F7FA"
        )

        self.user = user
        self.service = BookingService()

        self.all_bookings = []

        self.build_interface()
        self.load_bookings()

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
            text="Booking Approvals",
            font=("Arial", 26, "bold"),
            text_color="#1F2937"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            title_frame,
            text="Review and manage pending resource bookings",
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

        self.pending_card = self.create_stat_card(
            stats_frame,
            "Pending Approvals",
            "0"
        )

        self.pending_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        self.selected_card = self.create_stat_card(
            stats_frame,
            "Selected",
            "0"
        )

        self.selected_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10
        )

        self.visible_card = self.create_stat_card(
            stats_frame,
            "Visible Records",
            "0"
        )

        self.visible_card.pack(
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
            width=250,
            height=38,
            placeholder_text="Lecturer, campus or resource..."
        )

        self.search_entry.pack()

        self.search_entry.bind(
            "<KeyRelease>",
            self.search_bookings
        )

        # Status
        status_frame = ctk.CTkFrame(
            toolbar,
            fg_color="transparent"
        )

        status_frame.pack(
            side="left",
            padx=10,
            pady=15
        )

        ctk.CTkLabel(
            status_frame,
            text="Status",
            font=("Arial", 12, "bold"),
            text_color="#374151"
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        self.status_filter = ctk.CTkComboBox(
            status_frame,
            width=160,
            height=38,
            values=[
                "Pending",
                "All"
            ],
            command=self.filter_bookings
        )

        self.status_filter.set(
            "Pending"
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
            command=self.load_bookings
        ).pack(
            side="left",
            padx=10,
            pady=15
        )

        # Approve
        ctk.CTkButton(
            toolbar,
            text="✓  Approve",
            width=120,
            height=38,
            corner_radius=8,
            fg_color="#16A34A",
            hover_color="#15803D",
            font=("Arial", 12, "bold"),
            command=self.approve_booking
        ).pack(
            side="right",
            padx=(5, 15),
            pady=15
        )

        # Reject
        ctk.CTkButton(
            toolbar,
            text="✕  Reject",
            width=110,
            height=38,
            corner_radius=8,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            font=("Arial", 12, "bold"),
            command=self.reject_booking
        ).pack(
            side="right",
            padx=5,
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
            text="Booking Requests",
            font=("Arial", 17, "bold"),
            text_color="#1F2937"
        ).pack(
            side="left",
            pady=10
        )

        ctk.CTkLabel(
            table_header,
            text="Double-click a booking to select it",
            font=("Arial", 11),
            text_color="#9CA3AF"
        ).pack(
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
            "Start",
            "End",
            "Status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        widths = {
            "ID": 65,
            "Lecturer": 160,
            "Campus": 150,
            "Resource": 170,
            "Date": 110,
            "Start": 80,
            "End": 80,
            "Status": 110
        }

        for column in columns:

            self.table.heading(
                column,
                text=column
            )

            self.table.column(
                column,
                width=widths[column],
                minwidth=60,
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

        self.table.bind(
            "<<TreeviewSelect>>",
            self.update_selected_count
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
    # LOAD BOOKINGS
    # ============================================================

    def load_bookings(self):

        try:

            bookings = (
                self.service.get_pending_bookings()
            )

            # Campus administrators only see
            # bookings belonging to their campus.

            if (
                str(self.user[4]).lower()
                == "campus administrator"
            ):

                campus_id = self.user[5]

                campus = self.service.db.fetchone(
                    """
                    SELECT name
                    FROM campuses
                    WHERE id=?
                    """,
                    (campus_id,)
                )

                if campus:

                    campus_name = campus[0]

                    bookings = [
                        booking
                        for booking in bookings
                        if booking[2] == campus_name
                    ]

                else:

                    bookings = []

            self.all_bookings = bookings

            self.display_bookings(
                bookings
            )

            self.update_statistics()

        except Exception as e:

            CTkMessagebox(
                title="Error",
                message=(
                    "Unable to load booking approvals.\n\n"
                    f"{e}"
                ),
                icon="cancel"
            )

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

            status = str(
                booking[7]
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

        if not keyword:

            self.filter_bookings(
                self.status_filter.get()
            )

            return

        results = []

        for booking in self.all_bookings:

            searchable = " ".join(
                str(value).lower()
                for value in booking
            )

            if keyword in searchable:

                results.append(
                    booking
                )

        self.display_bookings(
            results
        )

        self.visible_card.value_label.configure(
            text=str(len(results))
        )

    # ============================================================
    # STATUS FILTER
    # ============================================================

    def filter_bookings(
        self,
        selected=None
    ):

        if selected is None:

            selected = (
                self.status_filter.get()
            )

        if selected == "All":

            results = self.all_bookings

        else:

            results = [
                booking
                for booking in self.all_bookings
                if str(booking[7]).lower()
                == selected.lower()
            ]

        self.display_bookings(
            results
        )

        self.visible_card.value_label.configure(
            text=str(len(results))
        )

    # ============================================================
    # STATISTICS
    # ============================================================

    def update_statistics(self):

        pending = sum(
            1
            for booking in self.all_bookings
            if str(booking[7]).lower()
            == "pending"
        )

        self.pending_card.value_label.configure(
            text=str(pending)
        )

        self.visible_card.value_label.configure(
            text=str(len(self.all_bookings))
        )

        self.selected_card.value_label.configure(
            text="0"
        )

    # ============================================================
    # SELECTION
    # ============================================================

    def update_selected_count(
        self,
        event=None
    ):

        selected = len(
            self.table.selection()
        )

        self.selected_card.value_label.configure(
            text=str(selected)
        )

    # ============================================================
    # GET SELECTED BOOKING
    # ============================================================

    def get_selected_booking(self):

        selected = self.table.selection()

        if not selected:

            CTkMessagebox(
                title="No Selection",
                message=(
                    "Please select a booking first."
                ),
                icon="warning"
            )

            return None

        values = self.table.item(
            selected[0]
        )["values"]

        return values

    # ============================================================
    # APPROVE
    # ============================================================

    def approve_booking(self):

        booking = (
            self.get_selected_booking()
        )

        if booking is None:
            return

        booking_id = booking[0]
        status = str(booking[7])

        if status.lower() != "pending":

            CTkMessagebox(
                title="Not Allowed",
                message=(
                    "Only pending bookings can be approved."
                ),
                icon="warning"
            )

            return

        answer = CTkMessagebox(
            title="Approve Booking",
            message=(
                f"Approve booking #{booking_id}?"
            ),
            icon="question",
            option_1="Cancel",
            option_2="Approve"
        )

        if answer.get() != "Approve":
            return

        try:

            success, message = (
                self.service.approve_booking(
                    booking_id,
                    self.user[0]
                )
            )

            CTkMessagebox(
                title="Approval",
                message=message,
                icon=(
                    "check"
                    if success
                    else "warning"
                )
            )

            self.load_bookings()

        except Exception as e:

            CTkMessagebox(
                title="Error",
                message=(
                    "Unable to approve booking.\n\n"
                    f"{e}"
                ),
                icon="cancel"
            )

    # ============================================================
    # REJECT
    # ============================================================

    def reject_booking(self):

        booking = (
            self.get_selected_booking()
        )

        if booking is None:
            return

        booking_id = booking[0]
        status = str(booking[7])

        if status.lower() != "pending":

            CTkMessagebox(
                title="Not Allowed",
                message=(
                    "Only pending bookings can be rejected."
                ),
                icon="warning"
            )

            return

        answer = CTkMessagebox(
            title="Reject Booking",
            message=(
                f"Reject booking #{booking_id}?"
            ),
            icon="question",
            option_1="Cancel",
            option_2="Reject"
        )

        if answer.get() != "Reject":
            return

        try:

            success, message = (
                self.service.reject_booking(
                    booking_id
                )
            )

            CTkMessagebox(
                title="Rejection",
                message=message,
                icon=(
                    "check"
                    if success
                    else "warning"
                )
            )

            self.load_bookings()

        except Exception as e:

            CTkMessagebox(
                title="Error",
                message=(
                    "Unable to reject booking.\n\n"
                    f"{e}"
                ),
                icon="cancel"
            )
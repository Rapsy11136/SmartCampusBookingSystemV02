import customtkinter as ctk
from tkinter import ttk
from CTkMessagebox import CTkMessagebox

from services.booking_service import BookingService


class MyBookingsFrame(ctk.CTkFrame):

    def __init__(self, master, user):
        super().__init__(
            master,
            fg_color="#F5F7FA"
        )

        self.user = user
        self.service = BookingService()

        # ============================================================
        # HEADER
        # ============================================================

        header = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=0,
            height=90
        )
        header.pack(
            fill="x",
            padx=0,
            pady=0
        )
        header.pack_propagate(False)

        title_container = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )
        title_container.pack(
            side="left",
            padx=30,
            pady=15
        )

        ctk.CTkLabel(
            title_container,
            text="My Bookings",
            font=("Arial", 26, "bold"),
            text_color="#1F2937"
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_container,
            text="View and manage your resource bookings",
            font=("Arial", 13),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

        # ============================================================
        # MAIN CONTENT
        # ============================================================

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

        # ============================================================
        # TOP SUMMARY CARDS
        # ============================================================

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

        self.cancelled_card = self.create_stat_card(
            stats_frame,
            "Cancelled",
            "0"
        )
        self.cancelled_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(10, 0)
        )

        # ============================================================
        # TOOLBAR
        # ============================================================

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
        search_container = ctk.CTkFrame(
            toolbar,
            fg_color="transparent"
        )
        search_container.pack(
            side="left",
            padx=15,
            pady=15
        )

        ctk.CTkLabel(
            search_container,
            text="Search",
            font=("Arial", 12, "bold"),
            text_color="#374151"
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        self.search = ctk.CTkEntry(
            search_container,
            width=280,
            height=38,
            placeholder_text="Search bookings..."
        )
        self.search.pack(side="left")

        self.search.bind(
            "<KeyRelease>",
            lambda event: self.filter_bookings()
        )

        # Refresh button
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

        # Cancel button
        ctk.CTkButton(
            toolbar,
            text="Cancel Booking",
            width=145,
            height=38,
            corner_radius=8,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            font=("Arial", 12, "bold"),
            command=self.cancel_booking
        ).pack(
            side="right",
            padx=15,
            pady=15
        )

        # ============================================================
        # TABLE CONTAINER
        # ============================================================

        table_container = ctk.CTkFrame(
            content,
            fg_color="white",
            corner_radius=12
        )
        table_container.pack(
            fill="both",
            expand=True
        )

        # Table title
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
            text="Booking History",
            font=("Arial", 17, "bold"),
            text_color="#1F2937"
        ).pack(
            side="left",
            pady=10
        )

        # ============================================================
        # TREEVIEW STYLE
        # ============================================================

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

        # ============================================================
        # TABLE
        # ============================================================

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
            height=15,
            selectmode="browse"
        )

        column_widths = {
            "ID": 70,
            "Campus": 150,
            "Resource": 180,
            "Date": 120,
            "Start": 90,
            "End": 90,
            "Status": 120
        }

        for col in columns:

            self.table.heading(
                col,
                text=col
            )

            self.table.column(
                col,
                anchor="center",
                width=column_widths.get(col, 120),
                minwidth=70
            )

        # Scrollbar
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

        # Double-click booking
        self.table.bind(
            "<Double-1>",
            self.show_booking_details
        )

        # ============================================================
        # LOAD DATA
        # ============================================================

        self.all_bookings = []

        self.load_bookings()

    # ================================================================
    # STAT CARD
    # ================================================================

    def create_stat_card(self, parent, title, value):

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

    # ================================================================
    # LOAD BOOKINGS
    # ================================================================

    def load_bookings(self):

        # Clear table
        for item in self.table.get_children():
            self.table.delete(item)

        try:

            self.all_bookings = self.service.get_bookings_by_lecturer(
                self.user[0]
            )

            self.update_statistics()

            self.display_bookings(
                self.all_bookings
            )

        except Exception as e:

            CTkMessagebox(
                title="Error",
                message=f"Unable to load bookings.\n\n{e}",
                icon="cancel"
            )

    # ================================================================
    # DISPLAY BOOKINGS
    # ================================================================

    def display_bookings(self, bookings):

        # Clear table
        for item in self.table.get_children():
            self.table.delete(item)

        for booking in bookings:

            item = self.table.insert(
                "",
                "end",
                values=booking
            )

            # Add status tag
            try:
                status = str(booking[6]).lower()

                if status == "approved":
                    self.table.item(
                        item,
                        tags=("approved",)
                    )

                elif status == "pending":
                    self.table.item(
                        item,
                        tags=("pending",)
                    )

                elif status == "cancelled":
                    self.table.item(
                        item,
                        tags=("cancelled",)
                    )

                elif status == "rejected":
                    self.table.item(
                        item,
                        tags=("rejected",)
                    )

            except Exception:
                pass

        # Status colours
        self.table.tag_configure(
            "approved",
            foreground="#15803D"
        )

        self.table.tag_configure(
            "pending",
            foreground="#B45309"
        )

        self.table.tag_configure(
            "cancelled",
            foreground="#6B7280"
        )

        self.table.tag_configure(
            "rejected",
            foreground="#B91C1C"
        )

    # ================================================================
    # SEARCH / FILTER
    # ================================================================

    def filter_bookings(self):

        search_text = self.search.get().strip().lower()

        if not search_text:

            self.display_bookings(
                self.all_bookings
            )

            return

        filtered = []

        for booking in self.all_bookings:

            booking_text = " ".join(
                str(value).lower()
                for value in booking
            )

            if search_text in booking_text:
                filtered.append(booking)

        self.display_bookings(
            filtered
        )

    # ================================================================
    # STATISTICS
    # ================================================================

    def update_statistics(self):

        total = len(self.all_bookings)

        pending = 0
        approved = 0
        cancelled = 0

        for booking in self.all_bookings:

            try:
                status = str(
                    booking[6]
                ).lower()

                if status == "pending":
                    pending += 1

                elif status == "approved":
                    approved += 1

                elif status == "cancelled":
                    cancelled += 1

            except Exception:
                continue

        self.total_card.value_label.configure(
            text=str(total)
        )

        self.pending_card.value_label.configure(
            text=str(pending)
        )

        self.approved_card.value_label.configure(
            text=str(approved)
        )

        self.cancelled_card.value_label.configure(
            text=str(cancelled)
        )

    # ================================================================
    # CANCEL BOOKING
    # ================================================================

    def cancel_booking(self):

        selected = self.table.selection()

        if not selected:

            CTkMessagebox(
                title="No Selection",
                message="Please select a booking to cancel.",
                icon="warning"
            )

            return

        booking = self.table.item(
            selected[0]
        )["values"]

        if not booking:
            return

        booking_id = booking[0]
        status = str(booking[6])

        # Only pending bookings can be cancelled
        if status.lower() != "pending":

            CTkMessagebox(
                title="Not Allowed",
                message="Only pending bookings can be cancelled.",
                icon="warning"
            )

            return

        # Confirmation
        confirm = CTkMessagebox(
            title="Cancel Booking",
            message=(
                f"Are you sure you want to cancel booking "
                f"#{booking_id}?"
            ),
            icon="question",
            option_1="Cancel",
            option_2="Yes"
        )

        if confirm.get() != "Yes":
            return

        try:

            self.service.cancel_booking(
                booking_id
            )

            CTkMessagebox(
                title="Success",
                message="Booking cancelled successfully.",
                icon="check"
            )

            self.load_bookings()

        except Exception as e:

            CTkMessagebox(
                title="Error",
                message=f"Unable to cancel booking.\n\n{e}",
                icon="cancel"
            )

    # ================================================================
    # BOOKING DETAILS
    # ================================================================

    def show_booking_details(self, event=None):

        selected = self.table.selection()

        if not selected:
            return

        booking = self.table.item(
            selected[0]
        )["values"]

        if not booking:
            return

        details = (
            f"Booking ID: {booking[0]}\n\n"
            f"Campus: {booking[1]}\n\n"
            f"Resource: {booking[2]}\n\n"
            f"Date: {booking[3]}\n\n"
            f"Start Time: {booking[4]}\n\n"
            f"End Time: {booking[5]}\n\n"
            f"Status: {booking[6]}"
        )

        CTkMessagebox(
            title="Booking Details",
            message=details,
            icon="info"
        )
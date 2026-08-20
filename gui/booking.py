import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
from tkcalendar import DateEntry
from datetime import datetime

from services.booking_service import BookingService
from gui.theme import COLORS, FONT


# =========================================================
# BOOKING TIME RULES
# =========================================================

START_TIME_SLOTS = [
    "07:00",
    "08:00",
    "09:00",
    "10:00",
    "11:00",
    "12:00",
    "13:00"
]

END_TIME_SLOTS = [
    "08:00",
    "09:00",
    "10:00",
    "11:00",
    "12:00",
    "13:00",
    "14:00"
]


class BookingFrame(ctk.CTkFrame):

    def __init__(self, master, user):

        super().__init__(
            master,
            fg_color=COLORS["background"]
        )

        self.user = user
        self.service = BookingService()

        # =====================================================
        # MAIN CONTAINER
        # =====================================================

        container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        container.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=25
        )

        # =====================================================
        # PAGE HEADER
        # =====================================================

        header = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            pady=(0, 15)
        )

        ctk.CTkLabel(
            header,
            text="Make a Booking",
            text_color=COLORS["text"],
            font=(FONT, 28, "bold"),
            anchor="w"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            header,
            text="Reserve a campus resource for your lecture.",
            text_color=COLORS["muted_text"],
            font=(FONT, 14),
            anchor="w"
        ).pack(
            anchor="w",
            pady=(4, 0)
        )

        # =====================================================
        # CONTENT AREA
        # =====================================================

        content = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        content.pack(
            fill="both",
            expand=True
        )

        # =====================================================
        # LEFT - BOOKING RULES
        # =====================================================

        rules_card = ctk.CTkFrame(
            content,
            width=300,
            fg_color=COLORS["surface"],
            corner_radius=15,
            border_width=1,
            border_color=COLORS["border"]
        )

        rules_card.pack(
            side="left",
            fill="y",
            padx=(0, 15)
        )

        rules_card.pack_propagate(False)

        # Rules header

        ctk.CTkLabel(
            rules_card,
            text="📋  Booking Rules",
            text_color=COLORS["text"],
            font=(FONT, 19, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            padx=20,
            pady=(22, 15)
        )

        # Rules

        rules = [
            "No bookings on Saturdays or Sundays.",
            "Bookings must be between 07:00 and 14:00.",
            "Maximum of 2 bookings per day.",
            "Start time must be before end time.",
            "A resource cannot be double booked.",
            "Booking date cannot be in the past.",
            "A booking purpose is required."
        ]

        for rule in rules:

            rule_frame = ctk.CTkFrame(
                rules_card,
                fg_color="transparent"
            )

            rule_frame.pack(
                fill="x",
                padx=20,
                pady=5
            )

            ctk.CTkLabel(
                rule_frame,
                text="✓",
                width=25,
                text_color=COLORS["success"],
                font=(FONT, 14, "bold"),
                anchor="n"
            ).pack(
                side="left"
            )

            ctk.CTkLabel(
                rule_frame,
                text=rule,
                text_color=COLORS["muted_text"],
                font=(FONT, 12),
                justify="left",
                anchor="w",
                wraplength=220
            ).pack(
                side="left",
                fill="x",
                expand=True
            )

        # Information box

        info = ctk.CTkFrame(
            rules_card,
            fg_color="#EFF6FF",
            corner_radius=10
        )

        info.pack(
            fill="x",
            padx=20,
            pady=(20, 10)
        )

        ctk.CTkLabel(
            info,
            text="💡 Tip",
            text_color=COLORS["primary"],
            font=(FONT, 13, "bold"),
            anchor="w"
        ).pack(
            anchor="w",
            padx=12,
            pady=(10, 3)
        )

        ctk.CTkLabel(
            info,
            text="Choose your resource and time carefully before submitting.",
            text_color=COLORS["muted_text"],
            font=(FONT, 11),
            justify="left",
            wraplength=240
        ).pack(
            anchor="w",
            padx=12,
            pady=(0, 10)
        )

        # =====================================================
        # RIGHT - BOOKING FORM
        # =====================================================

        form_card = ctk.CTkFrame(
            content,
            fg_color=COLORS["surface"],
            corner_radius=15,
            border_width=1,
            border_color=COLORS["border"]
        )

        form_card.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Form title

        ctk.CTkLabel(
            form_card,
            text="Booking Details",
            text_color=COLORS["text"],
            font=(FONT, 20, "bold"),
            anchor="w"
        ).pack(
            anchor="w",
            padx=25,
            pady=(22, 3)
        )

        ctk.CTkLabel(
            form_card,
            text="Complete the information below.",
            text_color=COLORS["muted_text"],
            font=(FONT, 12),
            anchor="w"
        ).pack(
            anchor="w",
            padx=25,
            pady=(0, 20)
        )

        # =====================================================
        # FORM
        # =====================================================

        form = ctk.CTkFrame(
            form_card,
            fg_color="transparent"
        )

        form.pack(
            fill="x",
            padx=25
        )

        # =====================================================
        # RESOURCE
        # =====================================================

        ctk.CTkLabel(
            form,
            text="Resource",
            text_color=COLORS["text"],
            font=(FONT, 13, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            pady=(0, 5)
        )

        resources = self.service.get_resources()

        self.resource_map = {
            r[1]: r[0]
            for r in resources
        }

        resource_names = list(
            self.resource_map.keys()
        )

        self.resource_menu = ctk.CTkOptionMenu(
            form,
            values=(
                resource_names
                if resource_names
                else ["No Resources"]
            ),
            width=400,
            height=40,
            corner_radius=8,
            fg_color=COLORS["primary"],
            button_color=COLORS["primary"],
            button_hover_color=COLORS["primary_hover"],
            dropdown_fg_color=COLORS["surface"],
            dropdown_hover_color="#EFF6FF",
            font=(FONT, 13)
        )

        self.resource_menu.pack(
            fill="x",
            pady=(0, 15)
        )

        # =====================================================
        # DATE
        # =====================================================

        ctk.CTkLabel(
            form,
            text="Booking Date",
            text_color=COLORS["text"],
            font=(FONT, 13, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            pady=(0, 5)
        )

        date_frame = ctk.CTkFrame(
            form,
            fg_color="transparent"
        )

        date_frame.pack(
            fill="x",
            pady=(0, 15)
        )

        self.date_entry = DateEntry(
            date_frame,
            width=18,
            background=COLORS["primary"],
            foreground="white",
            borderwidth=1,
            date_pattern="yyyy-mm-dd"
        )

        self.date_entry.pack(
            anchor="w"
        )

        # =====================================================
        # TIME SECTION
        # =====================================================

        time_frame = ctk.CTkFrame(
            form,
            fg_color="transparent"
        )

        time_frame.pack(
            fill="x",
            pady=(0, 15)
        )

        # Start time

        start_frame = ctk.CTkFrame(
            time_frame,
            fg_color="transparent"
        )

        start_frame.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 8)
        )

        ctk.CTkLabel(
            start_frame,
            text="Start Time",
            text_color=COLORS["text"],
            font=(FONT, 13, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            pady=(0, 5)
        )

        self.start_time = ctk.CTkOptionMenu(
            start_frame,
            values=START_TIME_SLOTS,
            height=40,
            corner_radius=8,
            fg_color=COLORS["primary"],
            button_color=COLORS["primary"],
            button_hover_color=COLORS["primary_hover"],
            font=(FONT, 13)
        )

        self.start_time.pack(
            fill="x"
        )

        # End time

        end_frame = ctk.CTkFrame(
            time_frame,
            fg_color="transparent"
        )

        end_frame.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(8, 0)
        )

        ctk.CTkLabel(
            end_frame,
            text="End Time",
            text_color=COLORS["text"],
            font=(FONT, 13, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            pady=(0, 5)
        )

        self.end_time = ctk.CTkOptionMenu(
            end_frame,
            values=END_TIME_SLOTS,
            height=40,
            corner_radius=8,
            fg_color=COLORS["primary"],
            button_color=COLORS["primary"],
            button_hover_color=COLORS["primary_hover"],
            font=(FONT, 13)
        )

        self.end_time.pack(
            fill="x"
        )

        # =====================================================
        # PURPOSE
        # =====================================================

        ctk.CTkLabel(
            form,
            text="Purpose",
            text_color=COLORS["text"],
            font=(FONT, 13, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            pady=(0, 5)
        )

        self.purpose = ctk.CTkTextbox(
            form,
            height=85,
            corner_radius=8,
            border_width=1,
            border_color=COLORS["input_border"],
            fg_color=COLORS["input"],
            text_color=COLORS["text"],
            font=(FONT, 13)
        )

        self.purpose.pack(
            fill="x",
            pady=(0, 20)
        )

        # =====================================================
        # SUBMIT BUTTON
        # =====================================================

        self.submit_button = ctk.CTkButton(
            form,
            text="✓  Submit Booking",
            height=45,
            corner_radius=10,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["white"],
            font=(FONT, 14, "bold"),
            command=self.submit_booking
        )

        self.submit_button.pack(
            fill="x",
            pady=(0, 20)
        )

    # =========================================================
    # SUBMIT BOOKING
    # =========================================================

    def submit_booking(self):

        try:

            print("========== BOOKING ==========")

            # -------------------------------------------------
            # RESOURCE
            # -------------------------------------------------

            resource_name = self.resource_menu.get()

            if resource_name not in self.resource_map:

                CTkMessagebox(
                    title="Booking Error",
                    message="Please select a valid resource.",
                    icon="warning"
                )

                return

            # -------------------------------------------------
            # USER
            # -------------------------------------------------

            lecturer_id = self.user[0]

            # -------------------------------------------------
            # RESOURCE ID
            # -------------------------------------------------

            resource_id = self.resource_map[
                resource_name
            ]

            # -------------------------------------------------
            # DATE
            # -------------------------------------------------

            booking_date = self.date_entry.get()

            selected_date = datetime.strptime(
                booking_date,
                "%Y-%m-%d"
            ).date()

            today = datetime.now().date()

            # -------------------------------------------------
            # PAST DATE
            # -------------------------------------------------

            if selected_date < today:

                CTkMessagebox(
                    title="Invalid Date",
                    message=(
                        "You cannot make a booking "
                        "for a past date."
                    ),
                    icon="warning"
                )

                return

            # -------------------------------------------------
            # WEEKEND
            # -------------------------------------------------

            if selected_date.weekday() >= 5:

                CTkMessagebox(
                    title="Weekend Booking",
                    message=(
                        "Bookings are not allowed on weekends.\n\n"
                        "Please select a Monday to Friday."
                    ),
                    icon="warning"
                )

                return

            # -------------------------------------------------
            # TIMES
            # -------------------------------------------------

            start_time = self.start_time.get()
            end_time = self.end_time.get()

            start = datetime.strptime(
                start_time,
                "%H:%M"
            )

            end = datetime.strptime(
                end_time,
                "%H:%M"
            )

            # -------------------------------------------------
            # START MUST BE BEFORE END
            # -------------------------------------------------

            if start >= end:

                CTkMessagebox(
                    title="Invalid Time",
                    message=(
                        "Start time must be earlier "
                        "than end time."
                    ),
                    icon="warning"
                )

                return

            # -------------------------------------------------
            # 14:00 CUTOFF
            # -------------------------------------------------

            cutoff = datetime.strptime(
                "14:00",
                "%H:%M"
            )

            if end > cutoff:

                CTkMessagebox(
                    title="Booking Time Restriction",
                    message=(
                        "Bookings cannot continue after 14:00.\n\n"
                        "Please select an end time of 14:00 or earlier."
                    ),
                    icon="warning"
                )

                return

            # -------------------------------------------------
            # PURPOSE
            # -------------------------------------------------

            purpose = self.purpose.get(
                "1.0",
                "end"
            ).strip()

            if not purpose:

                CTkMessagebox(
                    title="Missing Purpose",
                    message="Please enter the purpose of the booking.",
                    icon="warning"
                )

                return

            # -------------------------------------------------
            # CREATE BOOKING
            # -------------------------------------------------

            success, message = self.service.create_booking(
                lecturer_id,
                resource_id,
                booking_date,
                start_time,
                end_time,
                purpose
            )

            # -------------------------------------------------
            # RESULT
            # -------------------------------------------------

            CTkMessagebox(
                title="Booking Result",
                message=message,
                icon="check" if success else "warning"
            )

            if success:

                self.purpose.delete(
                    "1.0",
                    "end"
                )

        except ValueError:

            CTkMessagebox(
                title="Invalid Input",
                message="Please enter valid booking information.",
                icon="warning"
            )

        except Exception as e:

            print("BOOKING EXCEPTION:", e)

            CTkMessagebox(
                title="System Error",
                message=str(e),
                icon="cancel"
            )
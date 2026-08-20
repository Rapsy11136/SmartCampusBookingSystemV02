import customtkinter as ctk

from gui.theme import COLORS, FONT


class Sidebar(ctk.CTkFrame):

    def __init__(self, master, user):

        super().__init__(
            master,
            width=250,
            corner_radius=0,
            fg_color=COLORS["sidebar"]
        )

        self.master = master
        self.user = user

        self.pack(
            side="left",
            fill="y"
        )

        self.pack_propagate(False)

        role = str(
            user[4]
        ).strip().lower()

        # =====================================================
        # LOGO / HEADER
        # =====================================================

        logo_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        logo_frame.pack(
            fill="x",
            padx=20,
            pady=(30, 10)
        )

        ctk.CTkLabel(
            logo_frame,
            text="SC",
            width=50,
            height=50,
            corner_radius=12,
            fg_color=COLORS["primary"],
            text_color=COLORS["white"],
            font=(FONT, 20, "bold")
        ).pack(
            pady=(0, 10)
        )

        ctk.CTkLabel(
            logo_frame,
            text="Smart Campus",
            text_color=COLORS["white"],
            font=(FONT, 23, "bold")
        ).pack()

        ctk.CTkLabel(
            logo_frame,
            text="Booking System",
            text_color="#94A3B8",
            font=(FONT, 12)
        ).pack(
            pady=(2, 0)
        )

        # =====================================================
        # USER INFORMATION
        # =====================================================

        user_frame = ctk.CTkFrame(
            self,
            fg_color=COLORS["sidebar_hover"],
            corner_radius=12
        )

        user_frame.pack(
            fill="x",
            padx=15,
            pady=(20, 20)
        )

        ctk.CTkLabel(
            user_frame,
            text=user[1],
            text_color=COLORS["white"],
            font=(FONT, 14, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            padx=15,
            pady=(12, 2)
        )

        ctk.CTkLabel(
            user_frame,
            text=user[4],
            text_color="#CBD5E1",
            font=(FONT, 11),
            anchor="w"
        ).pack(
            fill="x",
            padx=15,
            pady=(0, 12)
        )

        # =====================================================
        # NAVIGATION LABEL
        # =====================================================

        ctk.CTkLabel(
            self,
            text="MENU",
            text_color="#64748B",
            font=(FONT, 11, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            padx=20,
            pady=(0, 8)
        )

        # =====================================================
        # DASHBOARD
        # =====================================================

        self.add_button(
            "🏠   Dashboard",
            self.master.show_home
        )

        # =====================================================
        # LECTURER
        # =====================================================

        if role == "lecturer":

            self.add_button(
                "📅   Make Booking",
                self.master.show_make_booking
            )

            self.add_button(
                "📖   My Bookings",
                self.master.show_my_bookings
            )

        # =====================================================
        # CAMPUS ADMINISTRATOR
        # =====================================================

        elif role == "campus administrator":

            self.add_button(
                "📚   Resources",
                self.master.show_resources
            )

            self.add_button(
                "📅   Bookings",
                self.master.show_bookings
            )

            self.add_button(
                "✅   Approvals",
                self.master.show_approvals
            )

            self.add_button(
                "📊   Reports",
                self.master.show_reports
            )

        # =====================================================
        # SYSTEM OPERATOR
        # =====================================================

        elif role == "system operator":

            self.add_button(
                "🏫   Campuses",
                self.master.show_campuses
            )

            self.add_button(
                "👥   Users",
                self.master.show_users
            )

            self.add_button(
                "📈   System Reports",
                self.master.show_reports
            )

            self.add_button(
                "✅   Approvals",
                self.master.show_approvals
            )

        # =====================================================
        # LOGOUT AREA
        # =====================================================

        logout_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        logout_frame.pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=20
        )

        ctk.CTkButton(
            logout_frame,
            text="🚪   Logout",
            height=42,
            corner_radius=10,
            fg_color=COLORS["danger"],
            hover_color=COLORS["danger_hover"],
            text_color=COLORS["white"],
            font=(FONT, 14, "bold"),
            command=self.master.logout
        ).pack(
            fill="x"
        )

    # =========================================================
    # NAVIGATION BUTTON
    # =========================================================

    def add_button(self, text, command):

        button = ctk.CTkButton(
            self,
            text=text,
            height=44,
            corner_radius=10,
            fg_color="transparent",
            hover_color=COLORS["sidebar_hover"],
            text_color="#CBD5E1",
            font=(FONT, 14),
            anchor="w",
            command=command
        )

        button.pack(
            fill="x",
            padx=15,
            pady=4
        )
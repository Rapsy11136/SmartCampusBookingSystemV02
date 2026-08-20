import customtkinter as ctk

from gui.theme import COLORS, FONT


class DashboardHome(ctk.CTkFrame):

    def __init__(
        self,
        master,
        user,
        total=0,
        available=0,
        booked=0
    ):

        super().__init__(
            master,
            fg_color=COLORS["background"]
        )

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
            pady=30
        )

        # =====================================================
        # HEADER
        # =====================================================

        header = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            pady=(0, 25)
        )

        ctk.CTkLabel(
            header,
            text=f"Welcome back, {user[1]} 👋",
            text_color=COLORS["text"],
            font=(FONT, 30, "bold"),
            anchor="w"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            header,
            text=(
                "Here's an overview of your Smart Campus "
                "booking system."
            ),
            text_color=COLORS["muted_text"],
            font=(FONT, 14),
            anchor="w"
        ).pack(
            anchor="w",
            pady=(5, 0)
        )

        # =====================================================
        # ROLE BADGE
        # =====================================================

        ctk.CTkLabel(
            header,
            text=f"  {user[4]}  ",
            fg_color=COLORS["primary"],
            text_color=COLORS["white"],
            corner_radius=8,
            font=(FONT, 12, "bold")
        ).pack(
            anchor="w",
            pady=(12, 0)
        )

        # =====================================================
        # STATISTICS
        # =====================================================

        stats_frame = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        stats_frame.pack(
            fill="x",
            pady=(0, 25)
        )

        self.create_card(
            stats_frame,
            "📚",
            "Total Resources",
            total,
            COLORS["primary"]
        ).pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        self.create_card(
            stats_frame,
            "✓",
            "Available",
            available,
            COLORS["success"]
        ).pack(
            side="left",
            fill="both",
            expand=True,
            padx=10
        )

        self.create_card(
            stats_frame,
            "📅",
            "Booked",
            booked,
            COLORS["warning"]
        ).pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        # =====================================================
        # INFORMATION PANEL
        # =====================================================

        info = ctk.CTkFrame(
            container,
            fg_color=COLORS["surface"],
            corner_radius=15,
            border_width=1,
            border_color=COLORS["border"]
        )

        info.pack(
            fill="x",
            pady=10
        )

        ctk.CTkLabel(
            info,
            text="Smart Campus Resource Management",
            text_color=COLORS["text"],
            font=(FONT, 20, "bold"),
            anchor="w"
        ).pack(
            anchor="w",
            padx=25,
            pady=(20, 5)
        )

        ctk.CTkLabel(
            info,
            text=(
                "Use the navigation menu on the left to manage "
                "resources, bookings, approvals and reports."
            ),
            text_color=COLORS["muted_text"],
            font=(FONT, 14),
            anchor="w",
            justify="left"
        ).pack(
            anchor="w",
            padx=25,
            pady=(0, 20)
        )

    # =========================================================
    # STATISTIC CARD
    # =========================================================

    def create_card(
        self,
        parent,
        icon,
        title,
        value,
        accent
    ):

        card = ctk.CTkFrame(
            parent,
            height=150,
            fg_color=COLORS["surface"],
            corner_radius=15,
            border_width=1,
            border_color=COLORS["border"]
        )

        card.pack_propagate(False)

        # Icon

        ctk.CTkLabel(
            card,
            text=icon,
            width=45,
            height=45,
            corner_radius=10,
            fg_color=accent,
            text_color=COLORS["white"],
            font=(FONT, 20, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 8)
        )

        # Title

        ctk.CTkLabel(
            card,
            text=title,
            text_color=COLORS["muted_text"],
            font=(FONT, 13),
            anchor="w"
        ).pack(
            anchor="w",
            padx=20
        )

        # Value

        ctk.CTkLabel(
            card,
            text=str(value),
            text_color=COLORS["text"],
            font=(FONT, 28, "bold"),
            anchor="w"
        ).pack(
            anchor="w",
            padx=20,
            pady=(2, 0)
        )

        return card
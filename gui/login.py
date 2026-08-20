import customtkinter as ctk

from services.auth_service import AuthService


class LoginFrame(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(
            master,
            corner_radius=0
        )

        self.master = master
        self.auth = AuthService()

        self.pack(
            fill="both",
            expand=True
        )

        # =========================================================
        # MAIN LAYOUT
        # =========================================================

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # =========================================================
        # LEFT BRANDING PANEL
        # =========================================================

        branding = ctk.CTkFrame(
            self,
            corner_radius=0
        )

        branding.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        branding.grid_rowconfigure(
            0,
            weight=1
        )

        branding.grid_columnconfigure(
            0,
            weight=1
        )

        branding_content = ctk.CTkFrame(
            branding,
            fg_color="transparent"
        )

        branding_content.grid(
            row=0,
            column=0,
            padx=60,
            sticky="nsew"
        )

        branding_content.grid_rowconfigure(
            0,
            weight=1
        )

        branding_content.grid_rowconfigure(
            4,
            weight=1
        )

        # Logo / Icon

        ctk.CTkLabel(
            branding_content,
            text="SC",
            font=("Arial", 42, "bold")
        ).grid(
            row=1,
            column=0,
            pady=(0, 20)
        )

        ctk.CTkLabel(
            branding_content,
            text="Smart Campus",
            font=("Arial", 32, "bold")
        ).grid(
            row=2,
            column=0
        )

        ctk.CTkLabel(
            branding_content,
            text="Resource Booking System",
            font=("Arial", 20)
        ).grid(
            row=3,
            column=0,
            pady=(5, 20)
        )

        ctk.CTkLabel(
            branding_content,
            text=(
                "A smarter way to manage campus resources,\n"
                "bookings and approvals."
            ),
            font=("Arial", 14),
            justify="center"
        ).grid(
            row=4,
            column=0,
            sticky="n"
        )

        # =========================================================
        # RIGHT LOGIN PANEL
        # =========================================================

        right_panel = ctk.CTkFrame(
            self,
            corner_radius=0
        )

        right_panel.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        right_panel.grid_rowconfigure(
            0,
            weight=1
        )

        right_panel.grid_columnconfigure(
            0,
            weight=1
        )

        # =========================================================
        # LOGIN CARD
        # =========================================================

        card = ctk.CTkFrame(
            right_panel,
            width=430,
            height=470,
            corner_radius=16
        )

        card.grid(
            row=0,
            column=0,
            padx=40,
            pady=40
        )

        card.grid_propagate(False)

        # =========================================================
        # HEADER
        # =========================================================

        ctk.CTkLabel(
            card,
            text="Welcome Back",
            font=("Arial", 28, "bold")
        ).pack(
            pady=(45, 5)
        )

        ctk.CTkLabel(
            card,
            text="Sign in to access your campus dashboard",
            font=("Arial", 13)
        ).pack(
            pady=(0, 30)
        )

        # =========================================================
        # EMAIL
        # =========================================================

        ctk.CTkLabel(
            card,
            text="Email Address",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=45
        )

        self.email_entry = ctk.CTkEntry(
            card,
            width=340,
            height=42,
            corner_radius=8,
            placeholder_text="Enter your email"
        )

        self.email_entry.pack(
            pady=(6, 15)
        )

        # =========================================================
        # PASSWORD
        # =========================================================

        ctk.CTkLabel(
            card,
            text="Password",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=45
        )

        self.password_entry = ctk.CTkEntry(
            card,
            width=340,
            height=42,
            corner_radius=8,
            placeholder_text="Enter your password",
            show="*"
        )

        self.password_entry.pack(
            pady=(6, 10)
        )

        # =========================================================
        # MESSAGE
        # =========================================================

        self.message = ctk.CTkLabel(
            card,
            text="",
            font=("Arial", 12),
            wraplength=340
        )

        self.message.pack(
            pady=(5, 5)
        )

        # =========================================================
        # LOGIN BUTTON
        # =========================================================

        ctk.CTkButton(
            card,
            text="Sign In",
            width=340,
            height=42,
            corner_radius=8,
            font=("Arial", 13, "bold"),
            command=self.login
        ).pack(
            pady=(8, 12)
        )

        # =========================================================
        # REGISTER
        # =========================================================

        ctk.CTkButton(
            card,
            text="Create New Account",
            width=340,
            height=38,
            corner_radius=8,
            fg_color="grey",
            border_width=1,
            command=self.master.show_register
        ).pack()

        # =========================================================
        # ENTER KEY
        # =========================================================

        self.email_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

        self.password_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

        self.email_entry.focus()

    # =========================================================
    # LOGIN
    # =========================================================

    def login(self):

        email = self.email_entry.get().strip()
        password = self.password_entry.get()

        # Basic GUI validation

        if not email:

            self.message.configure(
                text="Please enter your email.",
                text_color="red"
            )

            self.email_entry.focus()

            return

        if not password:

            self.message.configure(
                text="Please enter your password.",
                text_color="red"
            )

            self.password_entry.focus()

            return

        # =========================================================
        # AUTHENTICATION
        # =========================================================

        success, result = self.auth.login(
            email,
            password
        )

        if success:

            self.message.configure(
                text="Login successful.",
                text_color="green"
            )

            self.master.show_dashboard(
                result
            )

        else:

            self.message.configure(
                text=result,
                text_color="red"
            )
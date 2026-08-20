import customtkinter as ctk

from services.auth_service import AuthService


class RegisterFrame(ctk.CTkFrame):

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

        self.grid_columnconfigure(
            0,
            weight=1
        )

        self.grid_columnconfigure(
            1,
            weight=1
        )

        self.grid_rowconfigure(
            0,
            weight=1
        )

        # =========================================================
        # LEFT BRANDING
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

        branding.grid_columnconfigure(
            0,
            weight=1
        )

        branding.grid_rowconfigure(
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
            padx=50
        )

        ctk.CTkLabel(
            branding_content,
            text="SC",
            font=("Arial", 42, "bold")
        ).pack(
            pady=(0, 20)
        )

        ctk.CTkLabel(
            branding_content,
            text="Smart Campus",
            font=("Arial", 32, "bold")
        ).pack()

        ctk.CTkLabel(
            branding_content,
            text="Resource Booking System",
            font=("Arial", 20)
        ).pack(
            pady=(5, 20)
        )

        ctk.CTkLabel(
            branding_content,
            text=(
                "Create your account and gain access\n"
                "to smart campus resource management."
            ),
            font=("Arial", 14),
            justify="center"
        ).pack()

        # =========================================================
        # RIGHT PANEL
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
        # REGISTER CARD
        # =========================================================

        card = ctk.CTkFrame(
            right_panel,
            width=470,
            height=650,
            corner_radius=16
        )

        card.grid(
            row=0,
            column=0,
            padx=35,
            pady=25
        )

        card.grid_propagate(False)

        # =========================================================
        # HEADER
        # =========================================================

        ctk.CTkLabel(
            card,
            text="Create Account",
            font=("Arial", 28, "bold")
        ).pack(
            pady=(30, 4)
        )

        ctk.CTkLabel(
            card,
            text="Register for the Smart Campus system",
            font=("Arial", 13)
        ).pack(
            pady=(0, 20)
        )

        # =========================================================
        # FULL NAME
        # =========================================================

        ctk.CTkLabel(
            card,
            text="Full Name",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=55
        )

        self.fullname = ctk.CTkEntry(
            card,
            width=360,
            height=40,
            corner_radius=8,
            placeholder_text="Enter your full name"
        )

        self.fullname.pack(
            pady=(5, 8)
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
            padx=55
        )

        self.email = ctk.CTkEntry(
            card,
            width=360,
            height=40,
            corner_radius=8,
            placeholder_text="Enter your email"
        )

        self.email.pack(
            pady=(5, 8)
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
            padx=55
        )

        self.password = ctk.CTkEntry(
            card,
            width=360,
            height=40,
            corner_radius=8,
            placeholder_text="Create a password",
            show="*"
        )

        self.password.pack(
            pady=(5, 8)
        )

        # =========================================================
        # ROLE
        # =========================================================

        ctk.CTkLabel(
            card,
            text="Account Role",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=55,
            pady=(5, 0)
        )

        self.role = ctk.CTkOptionMenu(
            card,
            width=360,
            height=40,
            corner_radius=8,
            values=[
                "Lecturer",
                "Campus Administrator",
                "System Operator"
            ],
            command=self.role_changed
        )

        self.role.pack(
            pady=(5, 8)
        )

        # =========================================================
        # CAMPUS
        # =========================================================

        self.campus_label = ctk.CTkLabel(
            card,
            text="Campus",
            font=("Arial", 12, "bold")
        )

        self.campus_label.pack(
            anchor="w",
            padx=55,
            pady=(3, 0)
        )

        # Get campuses

        self.campuses = self.auth.get_campuses()

        self.campus_map = {
            campus[1]: campus[0]
            for campus in self.campuses
        }

        campus_names = list(
            self.campus_map.keys()
        )

        if campus_names:

            self.campus = ctk.CTkOptionMenu(
                card,
                width=360,
                height=40,
                corner_radius=8,
                values=campus_names
            )

            self.campus.pack(
                pady=(5, 8)
            )

        else:

            self.campus = None

            self.campus_label.configure(
                text="Campus: No campuses available"
            )

        # =========================================================
        # MESSAGE
        # =========================================================

        self.message = ctk.CTkLabel(
            card,
            text="",
            font=("Arial", 11),
            wraplength=360
        )

        self.message.pack(
            pady=(3, 3)
        )

        # =========================================================
        # REGISTER BUTTON
        # =========================================================

        self.register_button = ctk.CTkButton(
            card,
            text="Create Account",
            width=360,
            height=40,
            corner_radius=8,
            font=("Arial", 13, "bold"),
            command=self.register
        )

        self.register_button.pack(
            pady=(5, 8)
        )

        # =========================================================
        # BACK TO LOGIN
        # =========================================================

        self.back_button = ctk.CTkButton(
            card,
            text="Back to Login",
            width=360,
            height=36,
            corner_radius=8,
            fg_color="grey",
            border_width=1,
            command=self.back_to_login
        )

        self.back_button.pack()

        # =========================================================
        # INITIAL ROLE
        # =========================================================

        self.role_changed(
            self.role.get()
        )

    # =========================================================
    # ROLE CHANGED
    # =========================================================

    def role_changed(self, selected_role):

        if selected_role == "System Operator":

            if self.campus is not None:

                self.campus.configure(
                    state="disabled"
                )

            self.campus_label.configure(
                text="Campus: Not required"
            )

        else:

            if self.campus is not None:

                self.campus.configure(
                    state="normal"
                )

            self.campus_label.configure(
                text="Campus"
            )

    # =========================================================
    # BACK TO LOGIN
    # =========================================================

    def back_to_login(self):

        self.master.show_login()

    # =========================================================
    # REGISTER
    # =========================================================

    def register(self):

        fullname = self.fullname.get().strip()
        email = self.email.get().strip()
        password = self.password.get()
        role = self.role.get()

        # =========================================================
        # VALIDATION
        # =========================================================

        if not fullname:

            self.show_message(
                "Full name is required.",
                "red"
            )

            return

        if not email:

            self.show_message(
                "Email is required.",
                "red"
            )

            return

        if "@" not in email or "." not in email:

            self.show_message(
                "Please enter a valid email address.",
                "red"
            )

            return

        if not password:

            self.show_message(
                "Password is required.",
                "red"
            )

            return

        if len(password) < 6:

            self.show_message(
                "Password must be at least 6 characters.",
                "red"
            )

            return

        # =========================================================
        # CAMPUS
        # =========================================================

        campus_id = None

        if role != "System Operator":

            if self.campus is None:

                self.show_message(
                    "No campus is available. Please add a campus first.",
                    "red"
                )

                return

            campus_name = self.campus.get()

            if campus_name not in self.campus_map:

                self.show_message(
                    "Please select a campus.",
                    "red"
                )

                return

            campus_id = self.campus_map[
                campus_name
            ]

        # =========================================================
        # REGISTER USER
        # =========================================================

        success, message = self.auth.register(
            fullname,
            email,
            password,
            role,
            campus_id
        )

        if success:

            self.show_message(
                message,
                "green"
            )

            self.after(
                1200,
                self.master.show_login
            )

        else:

            self.show_message(
                message,
                "red"
            )

    # =========================================================
    # MESSAGE
    # =========================================================

    def show_message(
        self,
        message,
        colour
    ):

        self.message.configure(
            text=message,
            text_color=colour
        )
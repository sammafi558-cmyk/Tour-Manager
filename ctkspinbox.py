import customtkinter as ctk


class CTkSpinbox(ctk.CTkFrame):

    def __init__(self, master=None, from_=0, to=100, increment=1,
                 width=200, height=22, textvariable=None,
                 state="normal", command=None, **kwargs):

        super().__init__(master, width=width, height=height, **kwargs)

        self.from_ = from_
        self.to = to
        self.increment = increment
        self.command = command

        if textvariable:
            self.var = textvariable
        else:
            self.var = ctk.StringVar(value=str(from_))

        self.grid_columnconfigure(0, weight=1)

        self.entry = ctk.CTkEntry(
            self,
            textvariable=self.var,
            width=219,
            justify="center",
            border_width=0
        )

        self.entry.grid(
            row=0,
            column=0,
            rowspan=2,
            sticky="nsew",
            padx=(4, 2),
            pady=4
        )

        self.up = ctk.CTkButton(
            self,
            text="▲",
            width=24,
            height=12,
            command=self._inc
        )

        self.up.grid(
            row=0,
            column=1,
            padx=(0, 4),
            pady=(4, 1)
        )

        self.down = ctk.CTkButton(
            self,
            text="▼",
            width=24,
            height=12,
            command=self._dec
        )

        self.down.grid(
            row=1,
            column=1,
            padx=(0, 4),
            pady=(1, 4)
        )

        self.configure_state(state)

    def _value(self):

        try:
            return float(self.var.get())
        except:
            return self.from_

    def _set(self, v):

        if v < self.from_:
            v = self.from_

        if v > self.to:
            v = self.to

        if float(v).is_integer():
            v = int(v)

        self.var.set(str(v))

        if self.command:
            self.command()

    def _inc(self):
        self._set(self._value() + self.increment)

    def _dec(self):
        self._set(self._value() - self.increment)

    def get(self):
        return self.var.get()

    def set(self, v):
        self._set(float(v))

    def delete(self, start, end=None):
        self.entry.delete(start, end)

    def insert(self, index, string):
        self.entry.insert(index, string)

    def configure_state(self, state):

        self.entry.configure(state=state)

        if state == "disabled":
            st = "disabled"
        else:
            st = "normal"

        self.up.configure(state=st)
        self.down.configure(state=st)

    def configure(self, **kwargs):

        if "state" in kwargs:
            self.configure_state(kwargs.pop("state"))

        super().configure(**kwargs)

    config = configure

    def cget(self, key):

        if key == "from_":
            return self.from_

        if key == "to":
            return self.to

        if key == "increment":
            return self.increment

        return super().cget(key)
from datetime import datetime
from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle, Line

BG = (0.035, 0.055, 0.085, 1)
PANEL = (0.065, 0.09, 0.13, 1)
PANEL2 = (0.085, 0.115, 0.16, 1)
GOLD = (0.88, 0.69, 0.32, 1)
WHITE = (0.91, 0.93, 0.96, 1)
MUTED = (0.54, 0.60, 0.68, 1)
GREEN = (0.25, 0.75, 0.55, 1)
RED = (0.91, 0.37, 0.37, 1)

class Card(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=dp(14), spacing=dp(7), **kwargs)
        with self.canvas.before:
            Color(*PANEL)
            self.bg = RoundedRectangle(radius=[dp(14)])
        self.bind(pos=self._draw, size=self._draw)
    def _draw(self, *_):
        self.bg.pos = self.pos
        self.bg.size = self.size

def label(text, size=14, color=WHITE, bold=False, **kwargs):
    return Label(text=text, font_size=sp(size), color=color, bold=bold,
                 halign="left", valign="middle", **kwargs)

def sp(value):
    return dp(value)

class FundamentalApp(App):
    def build(self):
        Window.clearcolor = BG
        self.root_box = BoxLayout(orientation="vertical", spacing=dp(8), padding=[dp(12), dp(12), dp(12), dp(8)])
        self.header = self.make_header()
        self.root_box.add_widget(self.header)
        self.content = BoxLayout(orientation="vertical")
        self.root_box.add_widget(self.content)
        self.nav = self.make_nav()
        self.root_box.add_widget(self.nav)
        self.show_page("Dashboard")
        Clock.schedule_interval(self.update_clock, 30)
        return self.root_box

    def make_header(self):
        box = BoxLayout(size_hint_y=None, height=dp(58), spacing=dp(8))
        brand = BoxLayout(orientation="vertical", spacing=0)
        brand.add_widget(label("[b]US FUNDAMENTAL PRO[/b]", 16, GOLD, markup=True))
        brand.add_widget(label("MACROECONOMIC INTELLIGENCE", 9, MUTED))
        box.add_widget(brand)
        self.clock_label = label("INDONESIA • --:--", 10, MUTED)
        self.clock_label.halign = "right"
        box.add_widget(self.clock_label)
        return box

    def update_clock(self, *_):
        self.clock_label.text = "LOCAL • " + datetime.now().strftime("%H:%M")

    def make_nav(self):
        nav = BoxLayout(size_hint_y=None, height=dp(54), spacing=dp(5))
        for name in ["Dashboard", "Calendar", "Markets", "Analysis", "Settings"]:
            b = Button(text=name, font_size=dp(10), background_normal="", background_color=PANEL2,
                       color=GOLD if name == "Dashboard" else MUTED)
            b.bind(on_release=lambda btn, page=name: self.show_page(page))
            nav.add_widget(b)
        return nav

    def section(self, text):
        return label("[b]" + text + "[/b]", 14, GOLD, markup=True, size_hint_y=None, height=dp(28))

    def metric_card(self, title, value, note, color=WHITE):
        c = Card(size_hint_y=None, height=dp(104))
        c.add_widget(label(title.upper(), 10, MUTED))
        c.add_widget(label("[b]" + value + "[/b]", 21, color, markup=True))
        c.add_widget(label(note, 10, MUTED))
        return c

    def show_page(self, page):
        self.content.clear_widgets()
        scroll = ScrollView(do_scroll_x=False)
        body = BoxLayout(orientation="vertical", spacing=dp(12), padding=[0, dp(4), 0, dp(10)], size_hint_y=None)
        body.bind(minimum_height=body.setter("height"))

        if page == "Dashboard":
            body.add_widget(self.section("MARKET OVERVIEW"))
            status = Card(size_hint_y=None, height=dp(88))
            status.add_widget(label("[b]FUNDAMENTAL MONITOR[/b]", 12, WHITE, markup=True))
            status.add_widget(label("DEMO MODE  •  Live data connection not configured", 10, GOLD))
            status.add_widget(label("Values below are illustrative placeholders.", 10, MUTED))
            body.add_widget(status)

            grid = GridLayout(cols=2, spacing=dp(9), size_hint_y=None)
            grid.bind(minimum_height=grid.setter("height"))
            grid.add_widget(self.metric_card("DXY", "—", "Awaiting market-data API"))
            grid.add_widget(self.metric_card("US 10Y", "—", "Awaiting market-data API"))
            grid.add_widget(self.metric_card("US 2Y", "—", "Awaiting market-data API"))
            grid.add_widget(self.metric_card("Fed rate", "—", "Latest official release"))
            body.add_widget(grid)

            body.add_widget(self.section("ECONOMIC WATCHLIST"))
            for title, desc, impact in [
                ("CPI / Core CPI", "Consumer inflation • Monthly", "HIGH IMPACT"),
                ("Nonfarm Payrolls", "Employment growth • Monthly", "HIGH IMPACT"),
                ("FOMC Rate Decision", "Federal Reserve policy", "HIGH IMPACT"),
                ("PCE / Core PCE", "PCE inflation measure", "HIGH IMPACT"),
                ("PPI", "Producer-price inflation", "HIGH IMPACT"),
                ("Retail Sales", "Consumer spending", "MEDIUM IMPACT"),
            ]:
                c = Card(size_hint_y=None, height=dp(72), orientation="horizontal")
                left = BoxLayout(orientation="vertical", spacing=dp(2))
                left.add_widget(label("[b]" + title + "[/b]", 13, WHITE, markup=True))
                left.add_widget(label(desc, 10, MUTED))
                c.add_widget(left)
                tag = label(impact, 9, GOLD, size_hint_x=None, width=dp(100))
                tag.halign = "right"
                c.add_widget(tag)
                body.add_widget(c)

            body.add_widget(self.section("FUNDAMENTAL SNAPSHOT"))
            snap = Card(size_hint_y=None, height=dp(120))
            snap.add_widget(label("[b]USD & GOLD RELATIONSHIP[/b]", 12, WHITE, markup=True))
            snap.add_widget(label("No directional bias generated.", 13, GOLD))
            snap.add_widget(label("The analysis engine will compare inflation, labor, Fed expectations, DXY and Treasury yields after data integration.", 10, MUTED))
            body.add_widget(snap)

        elif page == "Calendar":
            body.add_widget(self.section("ECONOMIC CALENDAR"))
            c = Card(size_hint_y=None, height=dp(100))
            c.add_widget(label("[b]Calendar API not connected[/b]", 14, WHITE, markup=True))
            c.add_widget(label("Upcoming releases, actual, forecast and previous values will appear here.", 11, MUTED))
            c.add_widget(label("Timezone target: Asia/Jakarta", 10, GOLD))
            body.add_widget(c)
            body.add_widget(self.section("TRACKED RELEASES"))
            for item in ["CPI • Core CPI", "PPI • Core PPI", "NFP • Unemployment Rate", "FOMC • Fed Funds Rate", "PCE • Core PCE", "GDP • Retail Sales"]:
                body.add_widget(self.simple_row(item, "Waiting for provider data"))

        elif page == "Markets":
            body.add_widget(self.section("MARKET DATA"))
            for item in ["US Dollar Index (DXY)", "US Treasury 10-Year Yield", "US Treasury 2-Year Yield", "Gold (XAUUSD)", "EURUSD", "USDJPY"]:
                body.add_widget(self.simple_row(item, "No live quote • API pending"))
        elif page == "Analysis":
            body.add_widget(self.section("HYBRID FUNDAMENTAL ENGINE"))
            c = Card(size_hint_y=None, height=dp(150))
            c.add_widget(label("[b]Analysis status: NOT CONNECTED[/b]", 14, GOLD, markup=True))
            c.add_widget(label("Rule-based macro framework + AI interpretation.", 11, WHITE))
            c.add_widget(label("The engine will evaluate inflation, labor, growth, Fed policy, USD momentum and yield confirmation.", 10, MUTED))
            c.add_widget(label("No trade recommendation is produced from missing or stale data.", 10, GREEN))
            body.add_widget(c)
            for item in ["Inflation assessment", "Labor-market assessment", "Fed policy expectations", "USD strength assessment", "XAUUSD sensitivity"]:
                body.add_widget(self.simple_row(item, "Awaiting verified inputs"))
        else:
            body.add_widget(self.section("APPLICATION SETTINGS"))
            for item in ["Language: Indonesian", "Timezone: Asia/Jakarta", "Theme: Institutional Dark", "Data status: Demo mode", "API configuration: Backend stage"]:
                body.add_widget(self.simple_row(item, "Configured in later stage"))

        scroll.add_widget(body)
        self.content.add_widget(scroll)

        # Update nav emphasis
        for child, name in zip(self.nav.children[::-1], ["Dashboard", "Calendar", "Markets", "Analysis", "Settings"]):
            child.color = GOLD if name == page else MUTED
            child.background_color = (0.12, 0.14, 0.18, 1) if name == page else PANEL2

    def simple_row(self, title, detail):
        c = Card(size_hint_y=None, height=dp(66))
        c.add_widget(label("[b]" + title + "[/b]", 12, WHITE, markup=True))
        c.add_widget(label(detail, 10, MUTED))
        return c

if __name__ == "__main__":
    FundamentalApp().run()

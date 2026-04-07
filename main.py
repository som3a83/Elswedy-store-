from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class ElswedyWMS(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text='Elswedy Store - WMS', font_size='30sp'))
        
        btn_in = Button(text='إضافة وارد (IN)', size_hint_y=None, height=100, background_color=(0, 1, 0, 1))
        btn_out = Button(text='صرف (OUT)', size_hint_y=None, height=100, background_color=(1, 0, 0, 1))
        
        layout.add_widget(btn_in)
        layout.add_widget(btn_out)
        
        layout.add_widget(Label(text='نظام إدارة الـ 11 غرفة جاهز', font_size='15sp'))
        return layout

if __name__ == '__main__':
    ElswedyWMS().run()

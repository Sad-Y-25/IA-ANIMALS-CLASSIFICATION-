import os
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.popup import Popup
from plyer import filechooser
from keras.models import load_model
from keras.preprocessing import image
import numpy as np
from kivy.core.window import Window
kv = Builder.load_file('imageappui.kv')

Window.size = (400, 630)
Window.clearcolor = (0, 0, 0, 0)


class ImageAppUI(BoxLayout):
    def choose_picture(self):
        file_path = filechooser.open_file()
        if file_path:
            app = App.get_running_app()
            app.process_picture(file_path[0])


class ImageApp(App):
    def build(self):
        return ImageAppUI()

    def on_window_resize(self, window, width, height):
        self.root.background.size = (width, height)

    def process_picture(self, file_path):  
        
        model = load_model("/Users\DELL\Desktop\TO PROF\Final Projet\Model.h5")
       
        img = image.load_img(file_path, target_size=(224, 224))  
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array /= 255.  
        
        predictions = model.predict(img_array)
       
        top_class_index = np.argmax(predictions[0])

        class_names = ["Cheval", "Chien", "Elephant", "Mouton", "Oiseau"]
        top_class_label = class_names[top_class_index]

        top_probability = predictions[0][top_class_index]
   
        prediction_text = "{}: {:.2f}%".format(top_class_label, top_probability * 100)

        popup_content = Label(text=prediction_text)
        popup = Popup(title='Prediction ', content=popup_content, size_hint=(None, None), size=(400, 200))
        popup.background_color = (0.835, 0.592, 0.29, 1)  
        popup.open()


if __name__ == '__main__':
    ImageApp().run()

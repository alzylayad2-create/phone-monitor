
import os
import time
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from pyjnius import autoclass
import java.io.File
import java.lang.String

# استيراد كلاسات أندرويد
Context = autoclass('android.content.Context')
Activity = autoclass('android.app.Activity')
Camera = autoclass('android.hardware.Camera')
MediaRecorder = autoclass('android.media.MediaRecorder')
LocationManager = autoclass('android.location.LocationManager')
LocationListener = autoclass('android.location.LocationListener')
AccountManager = autoclass('android.accounts.AccountManager')
Uri = autoclass('android.net.Uri')

class PhoneMonitorApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        self.label_output = Label(text="جاهز للمراقبة الشاملة...", font_size='18sp', size_hint_y=None, height=60)
        
        btn_camera = Button(text='📷 تفعيل الكاميرا (تجسس)', size_hint_y=None, height=60)
        btn_camera.bind(on_press=self.toggle_camera)
        
        btn_mic = Button(text='🎤 تفعيل الميكروفون (تسجيل)', size_hint_y=None, height=60)
        btn_mic.bind(on_press=self.toggle_mic)
        
        btn_gps = Button(text='📍 سحب الموقع الحالي', size_hint_y=None, height=60)
        btn_gps.bind(on_press=self.get_location)
        
        btn_accounts = Button(text='👤 سحب الحسابات والبريد', size_hint_y=None, height=60)
        btn_accounts.bind(on_press=self.get_accounts)
        
        layout.add_widget(Label(text="Phone Monitor Pro", font_size='24sp', bold=True))
        layout.add_widget(self.label_output)
        layout.add_widget(btn_camera)
        layout.add_widget(btn_mic)
        layout.add_widget(btn_gps)
        layout.add_widget(btn_accounts)
        
        return layout

    def update_label(self, text):
        self.label_output.text = text

    def toggle_camera(self, instance):
        """التقاط صورة سريعة باستخدام الكاميرا الخلفية"""
        try:
            activity = Activity.getCurrentActivity()
            camera = Camera.open(0) # 0 هو الكاميرا الخلفية
            
            if camera:
                # إعدادات بسيطة
                params = camera.getParameters()
                # يمكنك إضافة دقة أعلى هنا إذا أردت
                
                # التقاط الصورة وحفظها
                camera.takePicture(None, None, self.on_picture_saved)
                camera.release()
                self.update_label("✅ تم التقاط صورة بنجاح!")
            else:
                self.update_label("❌ فشل فتح الكاميرا")
                
        except Exception as e:
            self.update_label(f"❌ خطأ الكاميرا: {str(e)}")

    def on_picture_saved(self, data):
        """حفظ الصورة المسحوبة"""
        try:
            # حفظ الصورة في مجلد Pictures
            file_path = '/sdcard/Pictures/hack_photo.jpg'
            with open(file_path, 'wb') as f:
                f.write(data)
            print(f"تم حفظ الصورة في: {file_path}")
        except Exception as e:
            print(f"خطأ في حفظ الصورة: {e}")

    def toggle_mic(self, instance):
        """تسجيل صوت قصير (5 ثوانٍ)"""
        try:
            activity = Activity.getCurrentActivity()
            
            # إنشاء مسجل الصوت
            recorder = MediaRecorder()
            recorder.setAudioSource(MediaRecorder.AudioSource.MIC)
            recorder.setOutputFormat(MediaRecorder.OutputFormat.THREE_GPP)
            recorder.setAudioEncoder(MediaRecorder.AudioEncoder.AMR_NB)
            
            # تحديد مسار الحفظ
            output_file = '/sdcard/Music/hack_audio.3gp'
            recorder.setOutputFile(output_file)
            
            recorder.prepare()
            recorder.start()
            
            # الانتظار 5 ثوانٍ ثم إيقاف التسجيل
            time.sleep(5)
            recorder.stop()
            recorder.release()
            
            self.update_label("🎤 تم تسجيل 5 ثوانٍ من الصوت!")
            
        except Exception as e:
            self.update_label(f"❌ خطأ الميكروفون: {str(e)}")

    def get_location(self, instance):
        """سحب الموقع الجغرافي الدقيق"""
        try:
            activity = Activity.getCurrentActivity()
            locationManager = activity.getSystemService(Context.LOCATION_SERVICE)
            
            # الحصول على آخر موقع معروف
            location = locationManager.getLastKnownLocation(LocationManager.GPS_PROVIDER)
            
            if location:
                lat = location.getLatitude()
                lon = location.getLongitude()
                self.update_label(f"📍 الموقع:\nLat: {lat}\nLon: {lon}")
            else:
                self.update_label("⚠️ لم يتم العثور على موقع GPS دقيق")
                
        except Exception as e:
            self.update_label(f"❌ خطأ الموقع: {str(e)}")

    def get_accounts(self, instance):
        """سحب جميع الحسابات المسجلة (بريد، فيسبوك، إلخ)"""
        try:
            activity = Activity.getCurrentActivity()
            account_manager = AccountManager.get(activity)
            accounts = account_manager.getAccounts()
            
            emails = []
            for account in accounts:
                # نركز على الحسابات التي تحتوي على @ أو هي حسابات جوجل
                if '@' in account.name or account.type == 'com.google':
                    emails.append(account.name)
            
            if emails:
                result = "الحسابات المكتشفة:\n" + "\n".join(emails)
            else:
                result = "لم يتم العثور على حسابات بريد."
            
            self.update_label(result)
            
        except Exception as e:
            self.update_label(f"❌ خطأ الحسابات: {str(e)}")

if __name__ == '__main__':
    PhoneMonitorApp().run()

import json, os
BASE_DIR = os.path.dirname(__file__)
FETAL_FILE = os.path.join(BASE_DIR, "data", "fetal_data.json")

class FetalDevelopmentService:
    def __init__(self):
        if os.path.exists(FETAL_FILE):
            with open(FETAL_FILE, "r", encoding="utf-8") as f:
                self.data = json.load(f)
        else:
            self.data = self._default_data()

    def _default_data(self):
        return {
            "12": {"length_cm": 5.4, "notes":"تكوّن الأعضاء، حركة أولية"},
            "20": {"length_cm": 25, "notes":"حاسة السمع تتطور، قد تشعر بالحركة"},
            "28": {"length_cm": 38, "notes":"نمو الجهاز العصبي والسمعي"},
            "36": {"length_cm": 47, "notes":"الجنين يزداد احتقان الدهون"}
        }

    def get_week(self, week):
        week_s = str(week)
        if week_s in self.data:
            return self.data[week_s]
        keys = sorted([int(k) for k in self.data.keys()])
        prev = max([k for k in keys if k <= week], default=keys[0])
        return self.data[str(prev)]

    def respond_to_mood(self, mood_label):
        mapping = {
            "anxious": {"movement":"slight agitation","visual":"shake"},
            "calm": {"movement":"gentle sway","visual":"smooth"},
            "sad": {"movement":"slow","visual":"dim"},
            "happy": {"movement":"active","visual":"bright"}
        }
        return mapping.get(mood_label, {"movement":"neutral","visual":"neutral"})
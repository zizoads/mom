import os
MODEL_DIR = "./data/models"

class TrainingManager:
    def __init__(self):
        os.makedirs(MODEL_DIR, exist_ok=True)

    def build_and_train(self, examples_df):
        return os.path.join(MODEL_DIR, "dummy_model.pkl")

    async def periodic_retrain(self, loop_minutes=1440):
        import asyncio
        while True:
            await asyncio.sleep(loop_minutes*60)
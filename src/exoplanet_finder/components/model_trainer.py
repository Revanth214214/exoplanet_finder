import torch
import torch.nn as nn

from exoplanet_finder.logging import logger


class ExoplanetCNN(nn.Module):

    def __init__(self):
        super().__init__()

        self.global_branch = nn.Sequential(

            nn.Conv1d(1, 16, kernel_size=5),
            nn.ReLU(),
            nn.MaxPool1d(2),

            nn.Conv1d(16, 32, kernel_size=5),
            nn.ReLU(),
            nn.MaxPool1d(2)
        )

        self.local_branch = nn.Sequential(

            nn.Conv1d(1, 16, kernel_size=5),
            nn.ReLU(),
            nn.MaxPool1d(2),

            nn.Conv1d(16, 32, kernel_size=5),
            nn.ReLU(),
            nn.MaxPool1d(2)
        )

        with torch.no_grad():

            dummy_global = torch.zeros(1, 1, 2001)
            dummy_local = torch.zeros(1, 1, 201)

            g = self.global_branch(dummy_global)
            l = self.local_branch(dummy_local)

            feature_size = (
                g.view(1, -1).shape[1]
                +
                l.view(1, -1).shape[1]
            )

        self.fc = nn.Sequential(

            nn.Linear(feature_size, 128),

            nn.ReLU(),

            nn.Linear(128, 1),

            nn.Sigmoid()
        )

    def forward(
        self,
        global_view,
        local_view
    ):

        g = self.global_branch(
            global_view
        )

        l = self.local_branch(
            local_view
        )

        g = g.view(
            g.size(0),
            -1
        )

        l = l.view(
            l.size(0),
            -1
        )

        x = torch.cat(
            [g, l],
            dim=1
        )

        return self.fc(x)

class ModelTrainer:

    def __init__(self, config):

        self.config = config

    def build_model(self):

        model = ExoplanetCNN()

        logger.info(
            "Exoplanet CNN model created successfully."
        )

        return model

    def save_model(
        self,
        model
    ):

        torch.save(
            model.state_dict(),
            self.config.trained_model_path
        )

        logger.info(
            f"Model saved at: "
            f"{self.config.trained_model_path}"
        )
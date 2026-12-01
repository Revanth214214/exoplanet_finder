import os
import numpy as np
import pandas as pd
import lightkurve as lk
from exoplanet_finder.logging import logger
class DataTransformation:

    def __init__(self, config):
        self.config = config

        # cache to avoid re-downloading same star
        self.lc_cache = {}

    def load_data(self):

        df = pd.read_csv(
            self.config.data_file,
            comment="#"
        )

        df = df[
            df["av_training_set"].isin(
                ["PC", "AFP", "NTP"]
            )
        ].copy()

        df["planet"] = (
            df["av_training_set"] == "PC"
        ).astype(int)

        logger.info(
            f"Loaded dataframe with shape {df.shape}"
        )

        return df

    def load_lc(self, kepid):

        if kepid in self.lc_cache:
            return self.lc_cache[kepid]

        search = lk.search_lightcurve(
            f"KIC {kepid}",
            mission="Kepler",
            cadence="long"
        )

        lc = (
            search
            .download_all()
            .stitch()
            .remove_nans()
        )

        self.lc_cache[kepid] = lc

        return lc

    def binned(
        self,
        phase,
        flux,
        lo,
        hi,
        n
    ):

        edges = np.linspace(
            lo,
            hi,
            n + 1
        )

        idx = np.digitize(
            phase,
            edges
        ) - 1

        out = np.array([
            np.median(flux[idx == i])
            if (idx == i).any()
            else np.nan
            for i in range(n)
        ])

        out[np.isnan(out)] = np.nanmedian(out)

        return out

    def make_views(
        self,
        lc,
        period,
        t0,
        duration_hr
    ):

        dur = duration_hr / 24

        mask = lc.create_transit_mask(
            period=period,
            transit_time=t0,
            duration=2 * dur
        )

        flat = lc.flatten(
            window_length=401,
            mask=mask
        )

        t = flat.time.value
        f = flat.flux.value

        phase = (
            (t - t0 + period / 2)
            % period
        ) - period / 2

        glob = self.binned(
            phase,
            f,
            -period / 2,
            period / 2,
            2001
        )

        loc = self.binned(
            phase,
            f,
            -4 * dur,
            4 * dur,
            201
        )

        depth = (
            1
            - np.median(
                f[
                    np.abs(phase)
                    < dur / 2
                ]
            )
        )

        norm = lambda v: (
            v - np.median(v)
        ) / abs(
            (v - np.median(v)).min()
        )

        return (
            norm(glob),
            norm(loc),
            depth
        )
import nbformat, numpy as np, pandas as pd, os

n = nbformat.read("Day99_V8.ipynb", 4)
nbformat.validate(n)
import tempfile

folder = tempfile.TemporaryDirectory()
os.chdir(folder.name)
r = np.random.default_rng(3)


def mock(path):
    name = path.split("/")[-1].split(".")[0]
    ids = np.arange(250 if "train" in path else 6)
    if name == "sample_submission":
        return pd.DataFrame(dict(USUBJID=ids[::-1], prediction=0))
    if name in ["train", "test"]:
        x = r.normal(size=len(ids))
        d = pd.DataFrame(
            dict(
                USUBJID=ids,
                STUDYTYPE=2 if name == "train" else ids % 2 + 1,
                METALOC4=x,
                OTHER=r.normal(size=len(x)),
            )
        )
        if name == "train":
            d["PROGRESSDAY"] = 100 + np.round(200 * np.exp(-x + r.normal(size=len(x))))
            d["PROGRESS"] = r.integers(0, 2, len(x))
        return d
    cols = {
        "VS": ["USUBJID", "VSTESTDAY", "HRTRATE", "DIABP", "SYSBP", "WEIGHT", "HEIGHT"],
        "ECOG": ["USUBJID", "ECOGDAY", "ECOG"],
        "ECG": [
            "USUBJID",
            "ECGDAY",
            "QTCFTIME",
            "QTINTERV",
            "QTINTERCAT",
            "QRSINTERV",
            "PRINTERV",
            "RRINTERV",
            "EGHEARTRAT",
        ],
        "QS1": ["USUBJID", "QSDAY", "SCORE1", "SCORE2", "SCORE3"],
        "QS2": ["USUBJID", "QSDAY", "SCORE4", "SCORE5"],
        "PriorMED": [
            "USUBJID",
            "PTMEDNAM",
            "PTMEDSTARTDAY",
            "PTMEDENDDAY",
            "PTMEDSET",
            "PTMEDBRESP",
            "PTMEDREAS",
        ],
        "PriorRAD": ["USUBJID", "RADIOSTARTDAY", "RADIOENDDAY", "RADIOSET", "RADIOLOC"],
        "PriorSUR": ["USUBJID", "SURGERYDAY", "SURGERYRESIDIS"],
    }[name]
    d = pd.DataFrame(r.normal(size=(len(ids) * 2, len(cols))), columns=cols)
    d["USUBJID"] = np.repeat(ids, 2)
    d.iloc[:, 1] = np.tile([10, 84], len(ids))
    if name.startswith("Prior"):
        for col in cols[2:]:
            if "DAY" not in col:
                d[col] = r.integers(1, 4, size=len(d))
        d = d.loc[d.USUBJID % 4 != 1].copy()
    if name == "VS":
        d.loc[d.USUBJID % 3 == 2, "WEIGHT"] = np.nan
    d.iloc[-1, 1] = 125
    return d


original_reader = pd.read_csv
pd.read_csv = mock
for c in n.cells:
    if c.cell_type == "code":
        exec(c.source)
assert submission.USUBJID.tolist() == [5, 4, 3, 2, 1, 0]
assert any(key.startswith("transition") for h in train_tokens for key in h)
assert len(submission.style.to_html()) > 100 and np.allclose(
    submission.prediction, risk[::-1]
)
pd.read_csv = original_reader
assert np.allclose(pd.read_csv("submission.csv").prediction, submission.prediction)
assert abs(results.V4.mean() - 0.73459) < 0.01
assert len(forecasts) == 15
assert not PFN_CHECKPOINT
print("V8 synthetic checks passed")

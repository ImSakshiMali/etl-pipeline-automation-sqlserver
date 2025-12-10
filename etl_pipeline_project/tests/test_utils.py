import os
from utils import read_file_to_df

def test_read_csv(tmp_path):
    p = tmp_path / "sample.csv"
    p.write_text("a,b\n1,2\n3,4")
    df = read_file_to_df(p)
    assert df.shape == (2,2)

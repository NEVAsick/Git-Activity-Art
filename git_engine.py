import datetime
import os
from pathlib import Path
from git import Repo

class GitArtEngine:
    def __init__(self, repo_path: str):
        self.repo = Repo(repo_path)

        self.art_file = Path(repo_path) / "art.txt"
        if not self.art_file.exists():
            self.art_file.write_text("Git Art\n", encoding="utf-8")

    def create_commits_for_pixel(self, date: datetime.date, level: int):
        if level <= 0:
            return

        original_env = os.environ.copy()

        try:
            seconds_in_day = 24 * 60 * 60
            step = seconds_in_day // (level + 1)

            for i in range(level):
                commit_time = (
                    datetime.datetime.combine(date, datetime.time.min)
                    + datetime.timedelta(seconds=step * (i + 1))
                )

                git_time = commit_time.strftime("%Y-%m-%dT%H:%M:%S")

                os.environ["GIT_AUTHOR_DATE"] = git_time
                os.environ["GIT_COMMITTER_DATE"] = git_time

                with self.art_file.open("a", encoding="utf-8") as f:
                    f.write(f"{commit_time.isoformat()}\n")

                self.repo.index.add(["art.txt"])
                self.repo.index.commit(f"art: {date.isoformat()} #{i + 1}")

        finally:
            os.environ.clear()
            os.environ.update(original_env)

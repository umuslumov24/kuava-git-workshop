# KUAVA newcomer lab · Git, GitHub & GitHub Actions

Work in pairs, with one personal repository per learner. You will reproduce a timestamp conversion error, propose a fix and ask your partner to review it. The log values are synthetic and have whole-millisecond precision.

## Set up your copy

1. Sign in to GitHub, open the workshop template and select **Use this template → Create a new repository**. Choose your account, name your repository `kuava-git-lab`, and give your partner read access.
2. In your new repository, open **Code → HTTPS** and copy the URL. In a terminal, type `git clone ` followed by the URL and press Enter. Then run the commands below. On Windows, substitute `py` for `python` if needed. On macOS or Linux you may need `python3`.
3. If this is your first commit on this computer, set your identity inside the cloned directory using `git config user.name "Your Name"` and `git config user.email "your GitHub email"`. You can use your GitHub no-reply email.

```sh
cd kuava-git-lab
python -m unittest -v
git switch -c fix/timestamps
```

The starter passes one whole-second case. Read the function in telemetry.py and predict its result for 1.5 seconds.

## Capture the bug in a test

Add this method inside TimestampTests in test_telemetry.py (keep the original test).

```python
    def test_fractional_seconds(self):
        self.assertEqual(to_ms(1.5), 1500)
```

Run these commands. Expect a failure showing 1000 rather than 1500. The failing commit records the behavior you want to fix.

```sh
python -m unittest -v
git diff
git add test_telemetry.py
git diff --staged
git commit -m "Reproduce fractional timestamp error"
git push -u origin fix/timestamps
```

On GitHub select **Compare & pull request** or **Pull requests → New pull request**. Set the base to main and compare to fix/timestamps in your personal repo. Give your PR a descriptive title, explain the failing input, and open it. In **Checks**, open the test job and expand the unittest step. Locate the failing assertion.

## Make the fix

In telemetry.py, multiply by 1000 before rounding to a whole millisecond. Run the tests and make a second commit on the same branch.

```sh
python -m unittest -v
git diff
git add telemetry.py
git commit -m "Preserve fractional seconds during conversion"
git push
```

Open the same PR. Share it with your partner. Check **Files changed** and verify the latest test job passed. Explain the two different runs to the instructor. Merge the PR after review.

## Homework

Switch to main, pull the merged change, and make a new branch.

```sh
git switch main
git pull --ff-only
git switch -c fix/negative-interval
```

Write a test requiring `to_ms(-0.1)` to raise `ValueError`. Use `with self.assertRaises(ValueError):` around the call. Implement the behavior and preserve the previous cases. Open a new PR, explain the contract, and submit its URL through the workshop homework form. Ensure the instructor can read it.

## If you get stuck

- No checks on the PR? Verify the file is at .github/workflows/test.yml on the branch and Actions is enabled in the repository. This workflow runs on pull requests. A push to main alone will not trigger it.
- Push rejected? Check `git remote -v` and confirm origin is your copy. Complete the GitHub sign-in prompt.
- Nothing to commit? Save the file, run `git status`, then stage the modified file.
- Git: https://git-scm.com/downloads · Python: https://www.python.org/downloads/ · GitHub Actions: https://docs.github.com/actions

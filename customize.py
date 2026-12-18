import glob, os, shutil

root = "CherryPick-Icons-0.3.11"
B = root + "/app/src/main/java/com/cosmod/launcherglass/"


def sub(path, pairs):
    s = open(path, encoding="utf-8").read()
    for old, new in pairs:
        assert old in s, (path, old)
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)


block = '''    group("contributors", R.string.ui_dashboard_authors) {
        item {
            LinkedRow(stringResource(R.string.ui_dashboard_contributors), null, R.drawable.ic_section_people,
                SettingsScreen.CONTRIBUTORS, capture, open)
        }
    }
'''
sub(B + "ui/kbe/KbeDashboard.kt", [
    (block, ""),
    ('Text("CherryPick",', 'Text("TweakDeckGlass",')])
sub(B + "ui/MainActivity.kt", [
    ("https://t.me/CherryPickIcons", "https://t.me/sultan_1328"),
    ('"CherryPick Icons ${BuildConfig', '"TweakDeckGlass ${BuildConfig'),
    ('"CherryPick-$filename.zip"', '"TweakDeckGlass-$filename.zip"'),
    ('to "CherryPick",', 'to "TweakDeckGlass",')])
sub(B + "util/DiagnosticReport.kt", [
    ('"CherryPick Icons ${BuildConfig', '"TweakDeckGlass ${BuildConfig'),
    ('"CherryPick_report_$timestamp.zip"', '"TweakDeckGlass_report_$timestamp.zip"')])

for f in glob.glob(root + "/app/src/*/res/values*/*.xml"):
    s = open(f, encoding="utf-8").read()
    n = (s.replace("CherryPick Icons", "TweakDeckGlass")
          .replace("CherryPick", "TweakDeckGlass")
          .replace("TweakDeck Glass", "TweakDeckGlass"))
    if n != s:
        open(f, "w", encoding="utf-8").write(n)

if os.path.isdir("overlay"):
    shutil.copytree("overlay", root, dirs_exist_ok=True)
pic = root + "/app/src/main/res/drawable-nodpi/pic_launcher_artwork.png"
if os.path.isfile(pic):
    os.replace(pic, root + "/app/src/main/res/drawable-nodpi/ic_launcher_artwork.png")
print("customize ok")

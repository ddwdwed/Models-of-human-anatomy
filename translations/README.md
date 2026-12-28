# Vietnamese terminology for the human atlas

[vi.tsv](vi.tsv) pairs each of the 7,298 English keys in [TA2.csv](../TA2.csv) with a Vietnamese label. The file uses UTF-8, one tab between fields, and the same order as TA2.csv. The join uses exact English names. Numeric NAVIDs in newer Blender files can refer to different structures than the numbers in TA2.csv.

## Try it in Blender 4.5 LTS

1. Download this repository and extract its Z-Anatomy.zip into the repository root. Keep the original .blend file.
2. From the repository root, run the following command with Blender on your PATH. Choose a new output filename.

   ```sh
   blender --background --factory-startup --disable-autoexec Z-Anatomy/Startup.blend --python-exit-code 1 --python translations/vietnamese.py -- Human-VI.blend
   ```

3. Install [Z-Translate.zip](https://github.com/Z-Anatomy/Blender-addons/blob/main/Z-Translate.zip) from the Blender-addons repository using **Edit → Preferences → Add-ons → Install from Disk**. Enable Z-Translate.
4. Open Human-VI.blend in a regular Blender session. In the 3D Viewport press **N → Z-Anatomy → Translate → Translate All** and choose **Tiếng Việt**. Look for **Xương đòn** (Clavicle) and **Xương đùi** (Femur). Choose **English** to switch back. The older app template defines its own operator with the same identifier, so use a regular session with only the current add-on handling translation.

The script creates a separate copy with a **0.Translations** text block. It preserves the old **Translations** block, adds missing collection NAVIDs in legacy files and keeps existing IDs in newer tables. It leaves the initial language and the geometry unchanged. A table that already contains Vietnamese is rejected to protect local edits.

The repository's older template has 7,284 rows. Of these, 7,257 match exactly. The other 27 retain English labels to avoid speculative substitutions. The table stores complete names. Blender 4.5 limits object names to 63 UTF-8 bytes and the existing add-on can shorten long names. Use the table for the full spelling.

## Validate the glossary

Run `python translations/vietnamese.py` without Blender to check for duplicate English keys, missing labels, delimiter errors and differences from the set of keys in TA2.csv.

## Credits and scope

Vietnamese terminology and editorial review by **Đỗ Thái Bình**. Reference works included Sobotta, Yokochi and selected Netter entries. The workflow included AI-assisted term matching, proposed translations, consistency checks and blind back-translation, with human review of selected discrepancies. Some labels remain uncertain. This is a study resource. Independent anatomical review and corrections are welcome.

The contribution contains terminology only. The glossary is shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) with attribution to Z-Anatomy and the Vietnamese contributor. See the [project licensing notes](../License.txt).

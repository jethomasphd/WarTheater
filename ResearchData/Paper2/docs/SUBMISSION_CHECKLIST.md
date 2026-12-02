# SSRN posting checklist

The paper is formatted as an SSRN working paper: a one-page cover with title, authors,
affiliation, abstract, keywords, JEL codes and suggested citation, followed by the main
text, declarations, references and a supplementary table. `bash run_all.sh` rebuilds the
PDF.

**Before posting, the authors must:**

- [ ] **Confirm author contributions** (Declarations; the proposed wording is marked
      "[Authors to confirm]").
- [ ] **State funding and competing interests** (Declarations; currently a placeholder).
- [ ] **Add individual institutional affiliations if wanted.** The paper lists all authors
      under the IranWar.ai Working Group. SSRN also asks for affiliations in its form.
- [ ] **Re-check Table 2's published figures** (`data/external_figures.csv`) on the day
      of posting, since official counts keep changing.

**To post on SSRN (ssrn.com → Submit a paper):**

1. Upload `manuscript/paper2_manuscript.pdf`.
2. Paste the title, abstract, keywords and JEL codes from `docs/SSRN_FORM.md`.
3. Add the four authors in order: Osei Mensah, Sharma, Alpysbekova, Thomas. Mark
   Thomas as the contact author.
4. Choose networks and eJournals (suggestions in `docs/SSRN_FORM.md`).

To edit the paper: change `manuscript/paper2_manuscript.template.md` and rerun
`bash run_all.sh`.

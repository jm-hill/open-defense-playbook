# Reporting & Testimony

An examination is finished when its report can survive cross-examination. This page covers what goes in the report and how US federal courts test it.

## Report Contents

The outline below combines the documentation fields in SWGDE 17-F-002, the reporting phase in NIST SP 800-86, and the limits in NIST IR 8354.

1. **Request and scope.** Who asked, what question, what legal authority covers the examination, and what was excluded.
2. **Items examined.** Each item with its identifiers and custody reference ([Appendix M.6](../appendices/m-evidence-handling.md#m6-chain-of-custody-record)).
3. **Acquisition and verification.** Method, tool and version, hash algorithm, and matching hash values, plus any read errors.
4. **Methods.** Each examination step, the tool and version, and why the step was chosen.
5. **Findings.** What the data shows, stated as facts with the artifact that supports each one.
6. **Interpretation.** What the findings mean, kept in a separate section from the facts, with the software version each interpretation depends on.
7. **Limitations.** What could not be examined, what may not have been found, and anything from deleted-file recovery that may be extraneous (the IR 8354 limits).
8. **Conclusions.** Answers to the questions in item 1, and nothing beyond them.

Keeping findings and interpretation separate is the same rule the [Insider Abuse](../incident-response/playbooks/mobile-insider-third-party/insider-abuse.md) play gives for case notes: record what the logs show, not what the person intended.

## Expert Testimony (FRE 702)

An examiner who offers opinions testifies as an expert. As amended December 1, 2023, Rule 702 requires the party offering the expert to show the court that it is more likely than not that:

- the expert's specialized knowledge will help the trier of fact,
- the testimony is based on sufficient facts or data,
- the testimony is the product of reliable principles and methods, and
- the opinion reflects a reliable application of those methods to the facts of the case.

The judge decides these questions before the jury hears the testimony. The Advisory Committee Note to the 2023 amendment states that courts treating the sufficiency of an expert's basis, or the application of the method, as questions of weight for the jury had applied Rules 702 and 104(a) incorrectly. For an examiner, the report's Methods and Limitations sections are the record the judge reads.

## Self-Authentication

Under FRE 902(13) and 902(14), a certification by a qualified person can authenticate system-generated records and hash-verified copies without live testimony, provided the proponent gives written notice under Rule 902(11). The certification establishes authenticity only; the opposing party can still object on hearsay, relevance, or confrontation grounds. [Appendix N.4](../appendices/n-us-legal-considerations.md#n4-authentication-and-admissibility) covers both rules.

## Preparing to Testify

SWGDE 23-Q-001, *Best Practices for Personnel Presenting Digital Evidence in Legal Proceedings* (v1.1, February 2, 2024), covers the examiner's side:

- **Know the rules of the jurisdiction.** Confer with the attorney calling you about which evidence rules apply, and consult counsel or the court beforehand about how the evidence will be presented.
- **Report only what the data represents,** clearly and without advocacy.
- **Answer concisely,** with only the detail needed to answer truthfully and completely, and explain findings in plain terms.
- **Stay inside your training.** An examiner trained only on computers should decline questions about mobile device examination and say why; another witness covers the gap.
- **Admit the limits of current knowledge.** Tools, software, and methods change constantly.
- **Plan the presentation.** Showing artifacts to the court may need a computer with enough memory and storage brought in for the purpose.
- **Keep your qualifications documented:** education, work history, training, certifications, number of devices examined, and number of times testified. Some jurisdictions require disclosure of professional history.
- **Expect impeachment disclosure.** Prior findings that a witness was not credible, or administrative discipline, may have to be disclosed to the defense under *Giglio v. United States*.

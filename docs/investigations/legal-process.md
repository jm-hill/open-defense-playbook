# Legal Process (US)

How government investigators obtain digital evidence in the United States. The organization-side view, including when a private responder becomes a government agent, is in [Appendix N](../appendices/n-us-legal-considerations.md).

## The DOJ Manual and What It Predates

The Department of Justice Computer Crime and Intellectual Property Section (CCIPS) publishes *Searching and Seizing Computers and Obtaining Electronic Evidence in Criminal Investigations*. The current edition is the third, from 2009. Chapters 1 and 2 cover Fourth Amendment search and seizure. Chapters 3 and 4 cover the statutes: the Wiretap Act (18 U.S.C. §§ 2510-22), the Stored Communications Act (§§ 2701-12), and the Pen Register and Trap and Trace statute (§§ 3121-27).

Two Supreme Court decisions after 2009 changed the Fourth Amendment chapters, so read the manual alongside them:

- ***Riley v. California* (June 25, 2014, unanimous).** Police must generally get a warrant before searching the data on a cell phone seized from a person they arrest. The search-incident-to-arrest exception does not cover the phone's contents.
- ***Carpenter v. United States* (June 22, 2018, 5-4).** Obtaining historical cell-site location information from a carrier is a Fourth Amendment search. The government generally needs a warrant supported by probable cause; a § 2703(d) court order is not enough.

## Stored Communications Act Process Tiers

18 U.S.C. § 2703 sets what process compels a provider to disclose each kind of data. The higher the tier, the more the government must show.

| Data | Process that compels disclosure |
|---|---|
| Basic subscriber information: name, address, records of session times and durations, length and types of service, subscriber number or identity including temporarily assigned network address, means and source of payment (§ 2703(c)(2)) | Administrative, grand jury, or trial subpoena, or anything higher |
| Other non-content records, such as connection logs and email headers (§ 2703(c)(1)) | § 2703(d) court order, a warrant, or the customer's consent |
| Contents of communications (§ 2703(a) and (b)) | Warrant for content held by an electronic communication service for 180 days or less. For other stored content, the statute also allows a subpoena or (d) order with prior notice to the customer |
| Historical cell-site location information | Warrant (*Carpenter*) |

A § 2703(d) order issues when the government offers "specific and articulable facts showing that there are reasonable grounds to believe" the records are relevant and material to an ongoing criminal investigation.

**The subpoena and (d)-order route for content.** In *United States v. Warshak* (6th Cir., December 14, 2010), the government had obtained about 27,000 of a defendant's emails from his provider with a subpoena under § 2703(b). The court held that "a subscriber enjoys a reasonable expectation of privacy in the contents of emails," that the government needs a warrant based on probable cause to compel them, and that the SCA is unconstitutional to the extent it allows less. The evidence still came in under the good-faith exception, but the court warned that after its decision a reasonable officer may no longer assume warrantless access is lawful. In March 2013 testimony to the House Judiciary Committee, Acting Assistant Attorney General Elana Tyrangiel said DOJ no longer defended treating email older than 180 days differently and that requiring a warrant for stored email "has considerable merit."

*Warshak* binds only the Sixth Circuit, and § 2703(b) has not been amended. In practice, plan on a warrant for any stored content.

## Preservation and Nondisclosure

- **Preservation, § 2703(f).** On request of a governmental entity, a provider must preserve records for 90 days pending legal process, extendable once by another 90 days. No court approval is needed, and investigators send these letters early because providers' retention periods are short. SWGDE 23-F-004 recommends preservation requests whenever there is a risk of loss or the risk is unknown.
- **Nondisclosure, § 2705(b).** Some providers notify the account holder when they receive legal process. A court order under § 2705(b) can bar that notice. CCIPS lists DOJ policies on seeking § 2705(b) orders from 2017, supplemented May 27, 2022.

## Cloud Data

SWGDE 23-F-004 (v1.1, 2025) states that legal process to the provider is typically the preferred option when compulsory process is needed, and that the provider is the preferred source when the account holder is the subject of the investigation. Using a seized device's saved access tokens to pull cloud data is a complex legal issue; the same document advises consulting counsel before doing it without consent.

## Remote Access Warrants (Rule 41(b)(6))

Before December 1, 2016, Federal Rule of Criminal Procedure 41(b) let a magistrate judge issue a warrant only for property in that judge's district, with a few listed exceptions. The rule had no answer for a computer whose location is hidden.

The Playpen investigation showed the gap. The FBI seized a child exploitation site on Tor in February 2015 and ran it from a government server in the Eastern District of Virginia. On February 20, 2015, a magistrate judge there issued one warrant for a network investigative technique (NIT): code delivered through the site that sent each visitor's real IP address and other identifiers back to the FBI. Court testimony later put the reach at more than 8,000 IP addresses in 120 countries. Courts held that the warrant exceeded Rule 41(b) as it then read, and the Third Circuit called it void from the start (*United States v. Werdene*, 2018). Every circuit that heard the issue still refused to suppress the evidence under the good-faith exception; the Second Circuit was the tenth (*United States v. Eldred*, 2019).

A tool that cannot be examined can still cost the case. In *United States v. Michaud* (W.D. Wash.), another Playpen prosecution, the defense asked for the NIT code to check that it collected only what the warrant allowed. The judge ruled in 2016 that the government had to disclose the code if it wanted to use the NIT evidence. The government would not disclose it, and the evidence was suppressed. In March 2017 the U.S. Attorney moved to dismiss the indictment, writing that the government "must now choose between disclosure of classified information and dismissal of its indictment. Disclosure is not currently an option."

Rule 41(b)(6), effective December 1, 2016, lets a magistrate judge in any district where activities related to a crime may have occurred issue a warrant to use remote access to search electronic storage media and seize or copy electronically stored information inside or outside that district when:

- **(A)** the district where the media or information is located has been concealed through technological means, or
- **(B)** in an investigation of a violation of 18 U.S.C. § 1030(a)(5), the media are protected computers that have been damaged without authorization and are located in five or more districts.

The rule speaks only to districts. It gives a U.S. judge no authority over a computer in another country, and a search there goes through the channels in [International Cooperation](international-cooperation.md).

## Compelled Unlocking (Fifth Amendment)

The Fifth Amendment bars the government from compelling a person to be a witness against himself, and it protects only testimonial acts. Courts disagree on whether making a suspect unlock a device is testimonial, and the Supreme Court has decided neither of the two questions below.

- **Passcodes.** State supreme courts are split. New Jersey allowed a compelled passcode under the foregone conclusion doctrine (*State v. Andrews*, 2020). Utah held that ordering a suspect to say his passcode aloud asks for a traditional testimonial statement, which the Fifth Amendment protects (*State v. Valdez*, 2023).
- **Biometrics.** The federal circuits are divided. The Ninth Circuit held that an officer who forcibly pressed a parolee's thumb to his phone compelled a nontestimonial act (*United States v. Payne*, April 17, 2024), and the Supreme Court denied review (No. 24-5871). The D.C. Circuit held that ordering a defendant to unlock his phone with his fingerprint violated the Fifth Amendment, because he chose the finger and so showed that he could open the phone (*United States v. Brown*, January 17, 2025). The D.C. Circuit distinguished *Payne* on that point.

The privilege limits only the government. An organization that can unlock its own devices without the user never needs to answer either question; the [Insider Abuse](../incident-response/playbooks/mobile-insider-third-party/insider-abuse.md) play checks this before devices are collected.

## Federal Statutes Investigators Charge Most

- Computer Fraud and Abuse Act, 18 U.S.C. § 1030, narrowed for "exceeds authorized access" by *Van Buren v. United States* (2021) ([N.3](../appendices/n-us-legal-considerations.md#n3-the-computer-fraud-and-abuse-act)).
- CCIPS also publishes *Prosecuting Computer Crimes* (2010) for charging guidance.

[Jump to content](#bodyContent)

Main menu

move to sidebar hide

Navigation

- [Main page](/wiki/Main_Page "Visit the main page [z]")

- [Contents](/wiki/Wikipedia:Contents "Guides to browsing Wikipedia")

- [Current events](/wiki/Portal:Current_events "Articles related to current events")

- [Random article](/wiki/Special:Random "Visit a randomly selected article [x]")

- [About Wikipedia](/wiki/Wikipedia:About "Learn about Wikipedia and how it works")

- [Contact us](//en.wikipedia.org/wiki/Wikipedia:Contact_us "How to contact Wikipedia")

Contribute

- [Help](/wiki/Help:Contents "Guidance on how to use and edit Wikipedia")

- [Learn to edit](/wiki/Help:Introduction "Learn how to edit Wikipedia")

- [Community portal](/wiki/Wikipedia:Community_portal "The hub for editors")

- [Recent changes](/wiki/Special:RecentChanges "A list of recent changes to Wikipedia [r]")

- [Upload file](/wiki/Wikipedia:File_upload_wizard "Add images or other media for use on Wikipedia")

- [Special pages](/wiki/Special:SpecialPages "A list of all special pages [q]")

[ ![Wikipedia](/static/images/mobile/copyright/wikipedia-wordmark-en-25.svg) ![The Free Encyclopedia](/static/images/mobile/copyright/wikipedia-tagline-en-25.svg)](/wiki/Main_Page)

[ Search](/wiki/Special:Search "Search Wikipedia [f]")

Search

- [Donate](https://donate.wikimedia.org/?wmf_source=donate&wmf_medium=sidebar&wmf_campaign=en.wikipedia.org&uselang=en)

- [Create account](/w/index.php?title=Special:CreateAccount&returnto=Elliptic+Curve+Digital+Signature+Algorithm "You are encouraged to create an account and log in; however, it is not mandatory")

- [Log in](/w/index.php?title=Special:UserLogin&returnto=Elliptic+Curve+Digital+Signature+Algorithm "You're encouraged to log in; however, it's not mandatory. [o]")

- [ Donate](https://donate.wikimedia.org/?wmf_source=donate&wmf_medium=sidebar&wmf_campaign=en.wikipedia.org&uselang=en)

- [ Create account](/w/index.php?title=Special:CreateAccount&returnto=Elliptic+Curve+Digital+Signature+Algorithm "You are encouraged to create an account and log in; however, it is not mandatory")

- [ Log in](/w/index.php?title=Special:UserLogin&returnto=Elliptic+Curve+Digital+Signature+Algorithm "You're encouraged to log in; however, it's not mandatory. [o]")

## Contents

move to sidebar hide

- [](#)

  (Top)

- [](#Key_and_signature_sizes)

  1 Key and signature sizes

- [](#Signature_generation_algorithm)

  2 Signature generation algorithm

- [](#Signature_verification_algorithm)

  3 Signature verification algorithm

  Toggle Signature verification algorithm subsection

  - [](#Correctness_of_the_algorithm)

    3\.1 Correctness of the algorithm

- [](#Public_key_recovery)

  4 Public key recovery

  Toggle Public key recovery subsection

  - [](#Correctness_of_the_recovery_algorithm)

    4\.1 Correctness of the recovery algorithm

- [](#Curves)

  5 Curves

- [](#Security)

  6 Security

  Toggle Security subsection

  - [](#Concerns)

    6\.1 Concerns

- [](#Implementations)

  7 Implementations

- [](#See_also)

  8 See also

- [](#References)

  9 References

- [](#Further_reading)

  10 Further reading

- [](#External_links)

  11 External links

# Elliptic Curve Digital Signature Algorithm

- [Català](https://ca.wikipedia.org/wiki/Algoritme_de_signatura_digital_de_corba_el%C2%B7l%C3%ADptica "Algoritme de signatura digital de corba el·líptica – Catalan")

- [Čeština](https://cs.wikipedia.org/wiki/ECDSA "ECDSA – Czech")

- [Deutsch](https://de.wikipedia.org/wiki/Elliptic_Curve_DSA "Elliptic Curve DSA – German")

- [Español](https://es.wikipedia.org/wiki/ECDSA "ECDSA – Spanish")

- [Suomi](https://fi.wikipedia.org/wiki/ECDSA "ECDSA – Finnish")

- [Français](https://fr.wikipedia.org/wiki/Elliptic_curve_digital_signature_algorithm "Elliptic curve digital signature algorithm – French")

- [Galego](https://gl.wikipedia.org/wiki/ECDSA "ECDSA – Galician")

- [Հայերեն](https://hy.wikipedia.org/wiki/ECDSA "ECDSA – Armenian")

- [Italiano](https://it.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm "Elliptic Curve Digital Signature Algorithm – Italian")

- [日本語](https://ja.wikipedia.org/wiki/%E6%A5%95%E5%86%86%E6%9B%B2%E7%B7%9ADSA "楕円曲線DSA – Japanese")

- [한국어](https://ko.wikipedia.org/wiki/%ED%83%80%EC%9B%90%EA%B3%A1%EC%84%A0_DSA "타원곡선 DSA – Korean")

- [Português](https://pt.wikipedia.org/wiki/ECDSA "ECDSA – Portuguese")

- [Русский](https://ru.wikipedia.org/wiki/ECDSA "ECDSA – Russian")

- [සිංහල](https://si.wikipedia.org/wiki/%E0%B6%89%E0%B6%BD%E0%B7%92%E0%B6%B4%E0%B7%8A%E0%B6%A7%E0%B7%92%E0%B6%9A_%E0%B7%80%E0%B6%9A%E0%B7%8A%E2%80%8D%E0%B6%BB_%E0%B6%A9%E0%B7%92%E0%B6%A2%E0%B7%92%E0%B6%A7%E0%B6%BD%E0%B7%8A_%E0%B6%85%E0%B6%AD%E0%B7%8A%E0%B7%83%E0%B6%B1%E0%B7%8A_%E0%B6%87%E0%B6%BD%E0%B7%8A%E0%B6%9C%E0%B7%9C%E0%B6%BB%E0%B7%92%E0%B6%AD%E0%B6%B8%E0%B6%BA "ඉලිප්ටික වක්‍ර ඩිජිටල් අත්සන් ඇල්ගොරිතමය – Sinhala")

- [Slovenčina](https://sk.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm "Elliptic Curve Digital Signature Algorithm – Slovak")

- [Türkçe](https://tr.wikipedia.org/wiki/Eliptik_e%C4%9Fri_dijital_imza_algoritmas%C4%B1 "Eliptik eğri dijital imza algoritması – Turkish")

- [Українська](https://uk.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm "Elliptic Curve Digital Signature Algorithm – Ukrainian")

- [Tiếng Việt](https://vi.wikipedia.org/wiki/ECDSA "ECDSA – Vietnamese")

- [中文](https://zh.wikipedia.org/wiki/%E6%A4%AD%E5%9C%86%E6%9B%B2%E7%BA%BF%E6%95%B0%E5%AD%97%E7%AD%BE%E5%90%8D%E7%AE%97%E6%B3%95 "椭圆曲线数字签名算法 – Chinese")

[Edit links](https://www.wikidata.org/wiki/Special:EntityPage/Q915079#sitelinks-wikipedia "Edit interlanguage links")

- [Article](/wiki/Elliptic_Curve_Digital_Signature_Algorithm "View the content page [c]")

- [Talk](/wiki/Talk:Elliptic_Curve_Digital_Signature_Algorithm "Discuss improvements to the content page [t]")

- [Read](/wiki/Elliptic_Curve_Digital_Signature_Algorithm)

- [Edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit "Edit the source code of this page [e]")

- [View history](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=history "Past revisions of this page [h]")

- [ Save](# "Add this page to your saved items")

Tools

move to sidebar hide

Actions

- [ Read](/wiki/Elliptic_Curve_Digital_Signature_Algorithm)

- [ Edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit "Edit the source code of this page [e]")

- [ View history](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=history "Past revisions of this page [h]")

- [ Save](# "Add this page to your saved items")

General

- [What links here](/wiki/Special:WhatLinksHere/Elliptic_Curve_Digital_Signature_Algorithm "List of all English Wikipedia pages containing links to this page [j]")

- [Related changes](/wiki/Special:RecentChangesLinked/Elliptic_Curve_Digital_Signature_Algorithm "Recent changes in pages linked from this page [k]")

- [Upload file](//en.wikipedia.org/wiki/Wikipedia:File_Upload_Wizard "Upload files [u]")

- [Permanent link](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&oldid=1391288360 "Permanent link to this revision of this page")

- [Page information](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=info "More information about this page")

- [Cite this page](/w/index.php?title=Special:CiteThisPage&page=Elliptic_Curve_Digital_Signature_Algorithm&id=1391288360&wpFormIdentifier=titleform "Information on how to cite this page")

- [Get shortened URL](/w/index.php?title=Special:UrlShortener&url=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FElliptic_Curve_Digital_Signature_Algorithm)

- [Switch to legacy parser](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&useparsoid=0)

Print/export

- [Download as PDF](/w/index.php?title=Special:DownloadAsPdf&page=Elliptic_Curve_Digital_Signature_Algorithm&action=show-download-screen "Download this page as a PDF file")

- [Printable version](javascript:print\(\); "Printable version of this page [p]")

In other projects

- [Wikidata item](https://www.wikidata.org/wiki/Special:EntityPage/Q915079 "Structured data on this page hosted by Wikidata [g]")

Appearance

move to sidebar hide

From Wikipedia, the free encyclopedia

Cryptographic algorithm for digital signatures

Not to be confused with [EdDSA](https://en.wikipedia.org/wiki/EdDSA "EdDSA").

In [cryptography](https://en.wikipedia.org/wiki/Cryptography "Cryptography"), the **Elliptic Curve Digital Signature Algorithm** (**ECDSA**) offers a variant of the [Digital Signature Algorithm](https://en.wikipedia.org/wiki/Digital_Signature_Algorithm "Digital Signature Algorithm") (DSA) which uses [elliptic-curve cryptography](https://en.wikipedia.org/wiki/Elliptic-curve_cryptography "Elliptic-curve cryptography").

## Key and signature sizes

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=1 "Edit section: Key and signature sizes")\]

As with elliptic-curve cryptography in general, the bit [size](https://en.wikipedia.org/wiki/Key_size "Key size") of the [private key](https://en.wikipedia.org/wiki/Private_key "Private key") believed to be needed for ECDSA is about twice the size of the [security level](https://en.wikipedia.org/wiki/Security_level "Security level"), in bits.[\[1\]](#cite_note-1) For example, at a security level of 80 bits—meaning an attacker requires a minimum of about 280 operations to find the private key—the size of an ECDSA private key would be 160 bits. On the other hand, the signature size is the same for both DSA and ECDSA: approximately 4t bits, where t is the exponent in the formula 2t, that is, about 320 bits for a security level of 80 bits, which is equivalent to 280 operations.

## Signature generation algorithm

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=2 "Edit section: Signature generation algorithm")\]

Suppose [Alice](https://en.wikipedia.org/wiki/Alice_and_Bob "Alice and Bob") wants to send a signed message to [Bob](https://en.wikipedia.org/wiki/Alice_and_Bob "Alice and Bob"). Initially, they must agree on the curve parameters (CURVE,G,n). In addition to the [field](https://en.wikipedia.org/wiki/Field_\(mathematics\) "Field (mathematics)") and equation of the curve, we need G, a base point of prime order on the curve; n is the additive order of the point G.

| Parameter |  |
| --- | --- |
| CURVE | the elliptic curve field and equation used |
| *G* | elliptic curve base point, a point on the curve that generates a [subgroup of large prime order n](https://en.wikipedia.org/wiki/Elliptic-curve_cryptography#Domain_parameters "Elliptic-curve cryptography") |
| *n* | integer order of *G*, means that n×G=O, where O is the identity element. |
| dA | the private key (randomly selected) |
| QA | the public key dA×G (calculated by elliptic curve) |
| *m* | the message to send |

The order n of the base point G **must be prime**. Indeed, we assume that every nonzero element of the [ring](https://en.wikipedia.org/wiki/Ring_\(mathematics\) "Ring (mathematics)") ℤ/nℤ is invertible, so that ℤ/nℤ must be a [field](https://en.wikipedia.org/wiki/Field_\(mathematics\) "Field (mathematics)"). It implies that n must be prime (cf. [Bézout's identity](https://en.wikipedia.org/wiki/Bézout's_identity "Bézout's identity")).

Alice creates a key pair, consisting of a private key integer dA, randomly selected in the interval \[1,n−1\]; and a public key curve point QA=dA×G. We use × to denote [elliptic curve point multiplication by a scalar](https://en.wikipedia.org/wiki/Elliptic_curve_point_multiplication "Elliptic curve point multiplication").

For Alice to sign a message m, she follows these steps:

1. Calculate e=HASH(m). (Here HASH is a [cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function "Cryptographic hash function"), such as [SHA-2](https://en.wikipedia.org/wiki/SHA-2 "SHA-2"), with the output converted to an integer.)

2. Let z be the Ln leftmost bits of e, where Ln is the bit length of the group order n. (Note that z can be *greater* than n but not *longer*.[\[2\]](#cite_note-2))

3. Select a **cryptographically secure random** integer k from \[1,n−1\].

4. Calculate the curve point (x1,y1)=k×G.

5. Calculate r=x1modn. If r=0, go back to step 3\.

6. Calculate s=k−1(z\+rdA)modn. If s=0, go back to step 3\.

7. The signature is the pair (r,s). (And (r,−smodn) is also a valid signature.)

As the standard notes, it is not only required for k to be secret, but it is also crucial to select different k for different signatures. Otherwise, the equation in step 6 can be solved for dA, the private key: given two signatures (r,s) and (r,s′), employing the same unknown k for different known messages m and m′, an attacker can calculate z and z′, and since s−s′=k−1(z−z′) (all operations in this paragraph are done modulo n) the attacker can find k=z−z′s−s′. Since s=k−1(z\+rdA), the attacker can now calculate the private key dA=sk−zr.

This implementation failure was used, for example, to extract the signing key used for the [PlayStation 3](https://en.wikipedia.org/wiki/PlayStation_3 "PlayStation 3") gaming-console.[\[3\]](#cite_note-3)

Another way ECDSA signature may leak private keys is when k is generated by a faulty [random number generator](https://en.wikipedia.org/wiki/Random_number_generator "Random number generator"). Such a failure in random number generation caused users of Android Bitcoin Wallet to lose their funds in August 2013\.[\[4\]](#cite_note-4)

To ensure that k is unique for each message, one may bypass random number generation completely and generate deterministic signatures by deriving k from both the message and the private key.[\[5\]](#cite_note-5)

## Signature verification algorithm

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=3 "Edit section: Signature verification algorithm")\]

For Bob to authenticate Alice's signature r,s on a message m, he must have a copy of her public-key curve point QA. Bob can verify QA is a valid curve point as follows:

1. Check that QA is not equal to the identity element O, and its coordinates are otherwise valid.

2. Check that QA lies on the curve.

3. Check that n×QA=O.

After that, Bob follows these steps:

1. Verify that r and s are integers in \[1,n−1\]. If not, the signature is invalid.

2. Calculate e=HASH(m), where HASH is the same function used in the signature generation.

3. Let z be the Ln leftmost bits of e.

4. Calculate u1=zs−1modn and u2=rs−1modn.

5. Calculate the curve point (x1,y1)=u1×G\+u2×QA. If (x1,y1)=O then the signature is invalid.

6. The signature is valid if r≡x1(modn), invalid otherwise.

Note that an efficient implementation would compute inverse s−1modn only once. Also, using Shamir's trick, a sum of two scalar multiplications u1×G\+u2×QA can be calculated faster than two scalar multiplications done independently.[\[6\]](#cite_note-6)

### Correctness of the algorithm

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=4 "Edit section: Correctness of the algorithm")\]

It is not immediately obvious why verification even functions correctly. To see why, denote as C the curve point computed in step 5 of verification,

: C=u1×G\+u2×QA

From the definition of the public key as QA=dA×G,

: C=u1×G\+u2dA×G

Because elliptic curve scalar multiplication distributes over addition,

: C=(u1\+u2dA)×G

Expanding the definition of u1 and u2 from verification step 4,

: C=(zs−1\+rdAs−1)×G

Collecting the common term s−1,

: C=(z\+rdA)s−1×G

Expanding the definition of s from signature step 6,

: C=(z\+rdA)(z\+rdA)−1(k−1)−1×G

Since the inverse of an inverse is the original element, and the product of an element's inverse and the element is the identity, we are left with

: C=k×G

From the definition of r, this is verification step 6\.

This shows only that a correctly signed message will verify correctly; other properties such as incorrectly signed messages failing to verify correctly and resistance to [cryptanalytic](https://en.wikipedia.org/wiki/Cryptanalysis "Cryptanalysis") attacks are required for a secure signature algorithm.

## Public key recovery

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=5 "Edit section: Public key recovery")\]

Given a message m and Alice's signature r,s on that message, Bob can (potentially) recover Alice's public key:[\[7\]](#cite_note-7)

1. Verify that r and s are integers in \[1,n−1\]. If not, the signature is invalid.

2. Calculate a curve point R=(x1,y1) where x1 is one of r, r\+n, r\+2n, etc. (provided x1 is not too large for the [field](https://en.wikipedia.org/wiki/Field_\(mathematics\) "Field (mathematics)") of the curve) and y1 is a value such that the curve equation is satisfied. Note that there may be several curve points satisfying these conditions, and each different R value results in a distinct recovered key.

3. Calculate e=HASH(m), where HASH is the same function used in the signature generation.

4. Let z be the Ln leftmost bits of e.

5. Calculate u1=−zr−1modn and u2=sr−1modn.

6. Calculate the curve point QA=(xA,yA)=u1×G\+u2×R.

7. The signature is valid if QA, matches Alice's public key.

8. The signature is invalid if all the possible R points have been tried and none match Alice's public key.

Note that an invalid signature, or a signature from a different message, will result in the recovery of an incorrect public key. The recovery algorithm can only be used to check validity of a signature if the signer's public key (or its hash) is known beforehand.

### Correctness of the recovery algorithm

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=6 "Edit section: Correctness of the recovery algorithm")\]

Start with the definition of QA from recovery step 6,

: QA=(xA,yA)=u1×G\+u2×R

From the definition R=(x1,y1)=k×G from signing step 4,

: QA=u1×G\+u2k×G

Because elliptic curve scalar multiplication distributes over addition,

: QA=(u1\+u2k)×G

Expanding the definition of u1 and u2 from recovery step 5,

: QA=(−zr−1\+skr−1)×G

Expanding the definition of s from signature step 6,

: QA=(−zr−1\+k−1(z\+rdA)kr−1)×G

Since the product of an element's inverse and the element is the identity, we are left with

: QA=(−zr−1\+(zr−1\+dA))×G

The first and second terms cancel each other out,

: QA=dA×G

From the definition of QA=dA×G, this is Alice's public key.

This shows that a correctly signed message will recover the correct public key, provided additional information was shared to uniquely calculate curve point R=(x1,y1) from signature value r.

## Curves

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=7 "Edit section: Curves")\]

The [Digital Signature Standard](https://en.wikipedia.org/wiki/Digital_Signature_Standard "Digital Signature Standard") was published in 1998 and included binary field curves besides prime field curves. The Digital Signature Standard is also known as FIPS 186\.

[SECG](https://en.wikipedia.org/wiki/SECG "SECG") first published  *SEC 2: Recommended Elliptic Curve Domain Parameters* in 2000, and then released version 2 in 2010\.[\[8\]](#cite_note-8)

In 2023, [NIST](https://en.wikipedia.org/wiki/NIST "NIST") published *Recommendations for Discrete Logarithm-based Cryptography: Elliptic Curve Domain Parameters* (referred to SP 800-186) which recommends curves from the previous documents,[\[9\]](#cite_note-9) including a curve that was previously chosen because it had not been adopted by NIST: secp256k1. SP 800-186 deprecated binary field curves, and a final edition of FIPS 186 was released, which points to SP 800-186 for elliptic curve domain parameter recommendations.

Some of the most notable curves are:

| NIST name | SECG name | Parameters | Notability |
| --- | --- | --- | --- |
| P-256 | secp256r1 | cryptographic hash (SHA-1) of a published seed sourced from lrand48, a [linear congruential generator](https://en.wikipedia.org/wiki/Linear_congruential_generator "Linear congruential generator")[\[10\]](#cite_note-anthropic-lrand48-10) | Stops being supported in [Google Chrome](https://en.wikipedia.org/wiki/Google_Chrome "Google Chrome") in March 2027[\[11\]](#cite_note-11) |
| *none* | secp256k1 | a = 0, b = 7 ([Koblitz curve](https://en.wikipedia.org/wiki/Koblitz_curve?action=edit&redlink=1 "Koblitz curve (page does not exist)")) | Used in the [Bitcoin protocol](https://en.wikipedia.org/wiki/Bitcoin_protocol "Bitcoin protocol")'s script |
| [P-384](https://en.wikipedia.org/wiki/P-384 "P-384") | secp384r1 | cryptographic hash like previous | Listed in [Commercial National Security Algorithm Suite](https://en.wikipedia.org/wiki/Commercial_National_Security_Algorithm_Suite "Commercial National Security Algorithm Suite") 1\.0, unlike P-256 |

## Security

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=8 "Edit section: Security")\]

In December 2010, a group calling itself *fail0verflow* announced the recovery of the ECDSA private key used by [Sony](https://en.wikipedia.org/wiki/Sony "Sony") to sign software for the [PlayStation 3](https://en.wikipedia.org/wiki/PlayStation_3 "PlayStation 3") game console. However, this attack only worked because Sony did not properly implement the algorithm, because k was static instead of random. As pointed out in the [Signature generation algorithm](#Signature_generation_algorithm) section above, this makes dA solvable, rendering the entire algorithm useless.[\[12\]](#cite_note-12)

On March 29, 2011, two researchers published an [IACR](https://en.wikipedia.org/wiki/International_Association_for_Cryptologic_Research "International Association for Cryptologic Research") paper[\[13\]](#cite_note-13) demonstrating that it is possible to retrieve a TLS private key of a server using [OpenSSL](https://en.wikipedia.org/wiki/OpenSSL "OpenSSL") that authenticates with Elliptic Curves DSA over a binary [field](https://en.wikipedia.org/wiki/Field_\(mathematics\) "Field (mathematics)") via a [timing attack](https://en.wikipedia.org/wiki/Timing_attack "Timing attack").[\[14\]](#cite_note-14) The vulnerability was fixed in OpenSSL 1\.0.0f.[\[15\]](#cite_note-15)

In August 2013, it was revealed that bugs in some implementations of the [Java](https://en.wikipedia.org/wiki/Java_\(programming_language\) "Java (programming language)") class [SecureRandom](https://docs.oracle.com/javase/10/docs/api/java/security/SecureRandom.html) sometimes generated collisions in the k value. This allowed hackers to recover private keys giving them the same control over bitcoin transactions as legitimate keys' owners had, using the same exploit that was used to reveal the PS3 signing key on some [Android](https://en.wikipedia.org/wiki/Android_\(operating_system\) "Android (operating system)") app implementations, which use Java and rely on ECDSA to authenticate transactions.[\[16\]](#cite_note-16)

This issue can be prevented by deterministic generation of k, as described by RFC 6979\.

### Concerns

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=9 "Edit section: Concerns")\]

Some concerns expressed about ECDSA:

1. *Political concerns*: the trustworthiness of [NIST](https://en.wikipedia.org/wiki/National_Institute_of_Standards_and_Technology "National Institute of Standards and Technology")\-produced curves being questioned after revelations were made that the [NSA](https://en.wikipedia.org/wiki/National_Security_Agency "National Security Agency") inserts [backdoors](https://en.wikipedia.org/wiki/Backdoor_\(computing\) "Backdoor (computing)") into software, hardware components and published standards; well-known cryptographers[\[17\]](#cite_note-17) have expressed[\[18\]](#cite_note-18)[\[19\]](#cite_note-19) doubts about how the NIST curves were designed, and voluntary tainting has already been proved in the past.[\[20\]](#cite_note-20)[\[21\]](#cite_note-21) (See also the *libssh [curve25519](https://en.wikipedia.org/wiki/Curve25519 "Curve25519") introduction*.[\[22\]](#cite_note-22)) On October 16th, 2026, Anthropic published an article revealing that one of their internal research models had "discovered the origins of the NIST P-192, P-224, P-256, P-384 and P-521 seeds,"[\[10\]](#cite_note-anthropic-lrand48-10)\[*[marketing material?](https://en.wikipedia.org/wiki/Wikipedia:Identifying_reliable_sources "Wikipedia:Identifying reliable sources")*\][\[23\]](#cite_note-23) significantly reducing the plausibility of the curves being backdoored.

2. *Technical concerns*: the difficulty of properly implementing the standard, its slowness, and design flaws which reduce security in insufficiently defensive implementations.[\[24\]](#cite_note-24)

## Implementations

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=10 "Edit section: Implementations")\]

Below is a list of cryptographic libraries that provide support for ECDSA:\[*[citation needed ](https://en.wikipedia.org/wiki/Wikipedia:Citation_needed "Wikipedia:Citation needed")*\]

- [Botan](https://en.wikipedia.org/wiki/Botan_\(programming_library\) "Botan (programming library)")

- [Bouncy Castle](https://en.wikipedia.org/wiki/Bouncy_Castle_\(cryptography\) "Bouncy Castle (cryptography)")

- [Crypto++](https://en.wikipedia.org/wiki/Crypto++ "Crypto++")

- [Crypto API (Linux)](https://en.wikipedia.org/wiki/Crypto_API_\(Linux\) "Crypto API (Linux)")

- [GnuTLS](https://en.wikipedia.org/wiki/GnuTLS "GnuTLS")

- [libgcrypt](https://en.wikipedia.org/wiki/Libgcrypt "Libgcrypt")

- [LibreSSL](https://en.wikipedia.org/wiki/LibreSSL "LibreSSL")

- [mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS "Mbed TLS")

- [Microsoft CryptoAPI](https://en.wikipedia.org/wiki/Microsoft_CryptoAPI "Microsoft CryptoAPI")

- [OpenSSL](https://en.wikipedia.org/wiki/OpenSSL "OpenSSL")

- [wolfCrypt](https://en.wikipedia.org/wiki/WolfCrypt "WolfCrypt")

## See also

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=11 "Edit section: See also")\]

- [EdDSA](https://en.wikipedia.org/wiki/EdDSA "EdDSA")

- [RSA (cryptosystem)](https://en.wikipedia.org/wiki/RSA_\(cryptosystem\) "RSA (cryptosystem)")

## References

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=12 "Edit section: References")\]

1. [↑](#cite_ref-1) Johnson, Don; Menezes, Alfred (1999). "The Elliptic Curve Digital Signature Algorithm (ECDSA)". *Certicom Research. Canada*. [CiteSeerX](https://en.wikipedia.org/wiki/CiteSeerX_\(identifier\) "CiteSeerX (identifier)") [10\.1.1.38.8014](https://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.38.8014). `{{`[`cite journal`](https://en.wikipedia.org/wiki/Template:Cite_journal "Template:Cite journal")`}}`: Cite uses deprecated parameter `|citeseerx=` ([help](https://en.wikipedia.org/wiki/Help:CS1_errors#deprecated_params "Help:CS1 errors"))

2. [↑](#cite_ref-2) ["NIST FIPS 186-4, July 2013, pp. 19 and 26"](http://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-4.pdf) (PDF). [Archived](https://web.archive.org/web/20161227093019/http://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-4.pdf) (PDF) from the original on December 27, 2016. Retrieved March 17, 2014.

3. [↑](#cite_ref-3) [Console Hacking 2010 \- PS3 Epic Fail](https://events.ccc.de/congress/2010/Fahrplan/attachments/1780_27c3_console_hacking_2010.pdf) [Archived](https://web.archive.org/web/20141215140847/http://events.ccc.de/congress/2010/Fahrplan/attachments/1780%5F27c3%5Fconsole%5Fhacking%5F2010.pdf) December 15, 2014, at the [Wayback Machine](https://en.wikipedia.org/wiki/Wayback_Machine "Wayback Machine"), page 123–128

4. [↑](#cite_ref-4) ["Android Security Vulnerability"](https://bitcoin.org/en/alert/2013-08-11-android). [Archived](https://web.archive.org/web/20190407170847/https://bitcoin.org/en/alert/2013-08-11-android) from the original on April 7, 2019. Retrieved February 24, 2015.

5. [↑](#cite_ref-5) Pornin, T. (2013). [*RFC 6979 \- Deterministic Usage of the Digital Signature Algorithm (DSA) and Elliptic Curve Digital Signature Algorithm (ECDSA)*](https://www.rfc-editor.org/rfc/rfc6979.html) (Technical report). [doi](https://en.wikipedia.org/wiki/Doi_\(identifier\) "Doi (identifier)"):[10\.17487/RFC6979](https://doi.org/10.17487%2FRFC6979). Retrieved February 24, 2015.

6. [↑](#cite_ref-6) ["The Double-Base Number System in Elliptic Curve Cryptography"](http://www.lirmm.fr/~imbert/talks/laurent_Asilomar_08.pdf) (PDF). [Archived](https://web.archive.org/web/20110726150643/http://www.lirmm.fr/~imbert/talks/laurent_Asilomar_08.pdf) (PDF) from the original on July 26, 2011. Retrieved April 22, 2014.

7. [↑](#cite_ref-7) Daniel R. L. Brown [SECG](https://en.wikipedia.org/wiki/SECG "SECG") SEC 1: Elliptic Curve Cryptography (Version 2\.0) [https://www.secg.org/sec1-v2.pdf](https://www.secg.org/sec1-v2.pdf)

8. [↑](#cite_ref-8) ["SEC 2"](https://www.secg.org/sec2-v2.pdf) (PDF). SECG. 2010\.

9. [↑](#cite_ref-9) ["Recommendations for Discrete Logarithm-based Cryptography: Elliptic Curve Domain Parameters"](https://csrc.nist.gov/pubs/sp/800/186/final). NIST. February 28, 2023\.

10. [1](#cite_ref-anthropic-lrand48_10-0) [2](#cite_ref-anthropic-lrand48_10-1) Wood, John (October 16, 2026). ["Claude reveals ECDSA curve origins"](https://www.anthropic.com/research/ecdsa-curve-origins). Retrieved October 16, 2026.

11. [↑](#cite_ref-11) ["Keeping HTTPS Connections Safe in Chrome"](https://blog.google/security/keeping-https-connections-safe-in-chrome/). Google. December 3, 2026\.

12. [↑](#cite_ref-12) Bendel, Mike (December 29, 2010). ["Hackers Describe PS3 Security As Epic Fail, Gain Unrestricted Access"](http://exophase.com/20540/hackers-describe-ps3-security-as-epic-fail-gain-unrestricted-access/). Exophase.com. [Archived](https://web.archive.org/web/20190407174117/https://www.exophase.com/20540/hackers-describe-ps3-security-as-epic-fail-gain-unrestricted-access/) from the original on April 7, 2019. Retrieved January 5, 2011.

13. [↑](#cite_ref-13) ["Cryptology ePrint Archive: Report 2011/232"](http://eprint.iacr.org/2011/232). [Archived](https://web.archive.org/web/20181208115720/https://eprint.iacr.org/2011/232) from the original on December 8, 2018. Retrieved February 24, 2015.

14. [↑](#cite_ref-14) ["Vulnerability Note VU#536044 \- OpenSSL leaks ECDSA private key through a remote timing attack"](https://www.kb.cert.org/vuls/id/536044). *www.kb.cert.org*. [Archived](https://web.archive.org/web/20190407195622/https://www.kb.cert.org/vuls/id/536044/) from the original on April 7, 2019. Retrieved May 24, 2011.

15. [↑](#cite_ref-15) ["Vulnerabilities"](https://www.openssl.org/news/vulnerabilities.html#CVE-2011-4108). OpenSSL Project. Retrieved June 13, 2026.

16. [↑](#cite_ref-16) ["Android bug batters Bitcoin wallets"](https://www.theregister.com/2013/08/12/android_bug_batters_bitcoin_wallets/). The Register. August 12, 2013\. [Archived](https://web.archive.org/web/20130815181104/http://www.theregister.co.uk/2013/08/12/android_bug_batters_bitcoin_wallets) from the original on August 15, 2013. Retrieved August 27, 2017.

17. [↑](#cite_ref-17) Schneier, Bruce (September 5, 2013). ["The NSA Is Breaking Most Encryption on the Internet"](https://www.schneier.com/blog/archives/2013/09/the_nsa_is_brea.html#c1675929). *Schneier on Security*. [Archived](https://web.archive.org/web/20171215132353/https://www.schneier.com/blog/archives/2013/09/the_nsa_is_brea.html#c1675929) from the original on December 15, 2017. Retrieved January 11, 2018.

18. [↑](#cite_ref-18) ["SafeCurves: choosing safe curves for elliptic-curve cryptography"](http://safecurves.cr.yp.to/rigid.html). October 25, 2013\. [Archived](https://web.archive.org/web/20190407195617/http://safecurves.cr.yp.to/rigid.html) from the original on April 7, 2019. Retrieved January 11, 2018.

19. [↑](#cite_ref-19) Bernstein, Daniel J.; [Lange, Tanja](https://en.wikipedia.org/wiki/Tanja_Lange "Tanja Lange") (May 31, 2013). ["Security dangers of the NIST curves"](https://www.hyperelliptic.org/tanja/vortraege/20130531.pdf) (PDF). [Archived](https://web.archive.org/web/20190528083030/https://www.hyperelliptic.org/tanja/vortraege/20130531.pdf) (PDF) from the original on May 28, 2019. Retrieved January 11, 2018.

20. [↑](#cite_ref-20) Schneier, Bruce (November 15, 2007). ["The Strange Story of Dual\_EC\_DRBG"](https://www.schneier.com/blog/archives/2007/11/the_strange_sto.html). *Schneier on Security*. [Archived](https://web.archive.org/web/20190423212823/https://www.schneier.com/blog/archives/2007/11/the_strange_sto.html) from the original on April 23, 2019. Retrieved January 11, 2018.

21. [↑](#cite_ref-21) Greenemeier, Larry (September 18, 2013). ["NSA Efforts to Evade Encryption Technology Damaged U.S. Cryptography Standard"](http://www.scientificamerican.com/article/nsa-nist-encryption-scandal/). Scientific American. [Archived](https://web.archive.org/web/20171224213856/https://www.scientificamerican.com/article/nsa-nist-encryption-scandal/) from the original on December 24, 2017. Retrieved January 11, 2018.

22. [↑](#cite_ref-22) ["curve25519-sha256@libssh.org.txt\\doc \- projects/libssh.git"](https://git.libssh.org/projects/libssh.git/tree/doc/curve25519-sha256@libssh.org.txt#n4). *libssh shared repository*. [Archived](https://web.archive.org/web/20190323030904/https://git.libssh.org/projects/libssh.git/tree/doc/curve25519-sha256@libssh.org.txt#n4) from the original on March 23, 2019. Retrieved January 11, 2018.

23. [↑](#cite_ref-23) ["The NIST Elliptic Curves Seeds Bounty Has Been Claimed"](https://words.filippo.io/seeds-solved/). *words.filippo.io*. October 16, 2026. Retrieved October 29, 2026.

24. [↑](#cite_ref-24) Bernstein, Daniel J. (March 23, 2014). ["How to design an elliptic-curve signature system"](http://blog.cr.yp.to/20140323-ecdsa.html). *The cr.yp.to blog*. [Archived](https://web.archive.org/web/20140323220738/http://blog.cr.yp.to/20140323-ecdsa.html) from the original on March 23, 2014. Retrieved January 11, 2018.

## Further reading

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=13 "Edit section: Further reading")\]

- Accredited Standards Committee [X9](http://www.x9.org), *ASC X9 Issues New Standard for Public Key Cryptography/ECDSA*, Oct. 6, 2020\. [Source](https://x9.org/asc-x9-issues-new-standard-for-public-key-cryptography-ecdsa/)

- Accredited Standards Committee [X9](http://www.x9.org), *American National Standard X9.62-2005, Public Key Cryptography for the Financial Services Industry, The Elliptic Curve Digital Signature Algorithm (ECDSA)*, November 16, 2005\.

- Certicom Research, [*Standards for efficient cryptography, SEC 1: Elliptic Curve Cryptography*](https://www.secg.org/sec1-v2.pdf), Version 2\.0, May 21, 2009\.

- López, J. and Dahab, R. [*An Overview of Elliptic Curve Cryptography*](http://citeseer.ist.psu.edu/viewdoc/summary?doi=10.1.1.37.2771), Technical Report IC-00-10, State University of Campinas, 2000\.

- [Daniel J. Bernstein](https://en.wikipedia.org/wiki/Daniel_J._Bernstein "Daniel J. Bernstein"), [Pippenger's exponentiation algorithm](http://cr.yp.to/papers/pippenger.pdf), 2002\.

- Daniel R. L. Brown, *Generic Groups, Collision Resistance, and ECDSA*, Designs, Codes and Cryptography, **35**, 119–152, 2005\. [ePrint version](http://eprint.iacr.org/2002/026)

- Ian F. Blake, Gadiel Seroussi, and [Nigel Smart](https://en.wikipedia.org/wiki/Nigel_Smart_\(cryptographer\) "Nigel Smart (cryptographer)"), editors, *Advances in Elliptic Curve Cryptography*, London Mathematical Society Lecture Note Series 317, Cambridge University Press, 2005\.

- Hankerson, D.; [Vanstone, S.](https://en.wikipedia.org/wiki/Scott_Vanstone "Scott Vanstone"); [Menezes, A.](https://en.wikipedia.org/wiki/Alfred_Menezes "Alfred Menezes") (2004). *Guide to Elliptic Curve Cryptography*. Springer Professional Computing. New York: [Springer](https://en.wikipedia.org/wiki/Springer_Science+Business_Media "Springer Science+Business Media"). [doi](https://en.wikipedia.org/wiki/Doi_\(identifier\) "Doi (identifier)"):[10\.1007/b97644](https://doi.org/10.1007%2Fb97644). [ISBN](https://en.wikipedia.org/wiki/ISBN_\(identifier\) "ISBN (identifier)") [0-387-95273-X](https://en.wikipedia.org/wiki/Special:BookSources/0-387-95273-X "Special:BookSources/0-387-95273-X"). [S2CID](https://en.wikipedia.org/wiki/S2CID_\(identifier\) "S2CID (identifier)") [720546](https://api.semanticscholar.org/CorpusID:720546).

## External links

\[[edit](/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&action=edit&section=14 "Edit section: External links")\]

- [Digital Signature Standard; includes info on ECDSA](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-4.pdf)

- [The Elliptic Curve Digital Signature Algorithm (ECDSA); provides an in-depth guide on ECDSA](https://web.archive.org/web/20160304101319/http://cs.ucsb.edu/~koc/ccs130h/notes/ecdsa-cert.pdf). [Wayback link](https://web.archive.org/web/20100627011540/http://cs.ucsb.edu/~koc/ccs130h/notes/ecdsa-cert.pdf)

- [v](https://en.wikipedia.org/wiki/Template:Cryptography_public-key "Template:Cryptography public-key") - [t](https://en.wikipedia.org/wiki/Template_talk:Cryptography_public-key "Template talk:Cryptography public-key") - [e](https://en.wikipedia.org/wiki/Special:EditPage/Template:Cryptography_public-key "Special:EditPage/Template:Cryptography public-key") [Public-key cryptography](https://en.wikipedia.org/wiki/Public-key_cryptography "Public-key cryptography") Algorithms [Integer factorization](https://en.wikipedia.org/wiki/Integer_factorization "Integer factorization") - [Benaloh](https://en.wikipedia.org/wiki/Benaloh_cryptosystem "Benaloh cryptosystem") - [Blum–Goldwasser](https://en.wikipedia.org/wiki/Blum–Goldwasser_cryptosystem "Blum–Goldwasser cryptosystem") - [Cayley–Purser](https://en.wikipedia.org/wiki/Cayley–Purser_algorithm "Cayley–Purser algorithm") - [Damgård–Jurik](https://en.wikipedia.org/wiki/Damgård–Jurik_cryptosystem "Damgård–Jurik cryptosystem") - [GMR](https://en.wikipedia.org/wiki/GMR_\(cryptography\) "GMR (cryptography)") - [Goldwasser–Micali](https://en.wikipedia.org/wiki/Goldwasser–Micali_cryptosystem "Goldwasser–Micali cryptosystem") - [Naccache–Stern](https://en.wikipedia.org/wiki/Naccache–Stern_cryptosystem "Naccache–Stern cryptosystem") - [Paillier](https://en.wikipedia.org/wiki/Paillier_cryptosystem "Paillier cryptosystem") - [Rabin](https://en.wikipedia.org/wiki/Rabin_signature_algorithm "Rabin signature algorithm") - [RSA](https://en.wikipedia.org/wiki/RSA_cryptosystem "RSA cryptosystem") - [Okamoto–Uchiyama](https://en.wikipedia.org/wiki/Okamoto–Uchiyama_cryptosystem "Okamoto–Uchiyama cryptosystem") - [Schmidt–Samoa](https://en.wikipedia.org/wiki/Schmidt-Samoa_cryptosystem "Schmidt-Samoa cryptosystem") [Discrete logarithm](https://en.wikipedia.org/wiki/Discrete_logarithm "Discrete logarithm") - [Boneh–Lynn–Shacham\|BLS](https://en.wikipedia.org/wiki/BLS_digital_signature "BLS digital signature") - [Cramer–Shoup](https://en.wikipedia.org/wiki/Cramer–Shoup_cryptosystem "Cramer–Shoup cryptosystem") - [DH](https://en.wikipedia.org/wiki/Diffie–Hellman_key_exchange "Diffie–Hellman key exchange") - [DSA](https://en.wikipedia.org/wiki/Digital_Signature_Algorithm "Digital Signature Algorithm") - [ECDH](https://en.wikipedia.org/wiki/Elliptic-curve_Diffie–Hellman "Elliptic-curve Diffie–Hellman") - [X25519](https://en.wikipedia.org/wiki/Curve25519 "Curve25519") - [X448](https://en.wikipedia.org/wiki/Curve448 "Curve448") - [ECDSA](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) - [EdDSA](https://en.wikipedia.org/wiki/EdDSA "EdDSA") - [Ed25519](https://en.wikipedia.org/wiki/EdDSA#Ed25519 "EdDSA") - [Ed448](https://en.wikipedia.org/wiki/EdDSA#Ed448 "EdDSA") - [ECMQV](https://en.wikipedia.org/wiki/ECMQV "ECMQV") - [EKE](https://en.wikipedia.org/wiki/Encrypted_key_exchange "Encrypted key exchange") - [ElGamal](https://en.wikipedia.org/wiki/ElGamal_encryption "ElGamal encryption") - [signature scheme](https://en.wikipedia.org/wiki/ElGamal_signature_scheme "ElGamal signature scheme") - [MQV](https://en.wikipedia.org/wiki/MQV "MQV") - [Schnorr](https://en.wikipedia.org/wiki/Schnorr_signature "Schnorr signature") - [SPEKE](https://en.wikipedia.org/wiki/SPEKE "SPEKE") - [SRP](https://en.wikipedia.org/wiki/Secure_Remote_Password_protocol "Secure Remote Password protocol") - [STS](https://en.wikipedia.org/wiki/Station-to-Station_protocol "Station-to-Station protocol") [Lattice/SVP/CVP](https://en.wikipedia.org/wiki/Lattice-based_cryptography "Lattice-based cryptography")/[LWE](https://en.wikipedia.org/wiki/Learning_with_errors "Learning with errors")/[SIS](https://en.wikipedia.org/wiki/Short_integer_solution_problem "Short integer solution problem") - [BLISS](https://en.wikipedia.org/wiki/BLISS_signature_scheme "BLISS signature scheme") - [FN-DSA (Falcon)](https://en.wikipedia.org/wiki/Falcon_\(signature_scheme\) "Falcon (signature scheme)") - [ML-KEM (Kyber)](https://en.wikipedia.org/wiki/ML-KEM "ML-KEM") - [ML-DSA (Dilithium)](https://en.wikipedia.org/wiki/ML-DSA "ML-DSA") - [NewHope](https://en.wikipedia.org/wiki/NewHope "NewHope") - [NTRUEncrypt](https://en.wikipedia.org/wiki/NTRUEncrypt "NTRUEncrypt") - [NTRUSign](https://en.wikipedia.org/wiki/NTRUSign "NTRUSign") - [RLWE-KEX](https://en.wikipedia.org/wiki/Ring_learning_with_errors_key_exchange "Ring learning with errors key exchange") - [RLWE-SIG](https://en.wikipedia.org/wiki/Ring_learning_with_errors_signature "Ring learning with errors signature") Others - [AE](https://en.wikipedia.org/wiki/Algebraic_Eraser "Algebraic Eraser") - [CEILIDH](https://en.wikipedia.org/wiki/CEILIDH "CEILIDH") - [EPOC](https://en.wikipedia.org/wiki/Efficient_Probabilistic_Public-Key_Encryption_Scheme "Efficient Probabilistic Public-Key Encryption Scheme") - [HFE](https://en.wikipedia.org/wiki/Hidden_Field_Equations "Hidden Field Equations") - [IES](https://en.wikipedia.org/wiki/Integrated_Encryption_Scheme "Integrated Encryption Scheme") - [Lamport](https://en.wikipedia.org/wiki/Lamport_signature "Lamport signature") - [McEliece](https://en.wikipedia.org/wiki/McEliece_cryptosystem "McEliece cryptosystem") - [Merkle–Hellman](https://en.wikipedia.org/wiki/Merkle–Hellman_knapsack_cryptosystem "Merkle–Hellman knapsack cryptosystem") - [Naccache–Stern knapsack cryptosystem](https://en.wikipedia.org/wiki/Naccache–Stern_knapsack_cryptosystem "Naccache–Stern knapsack cryptosystem") - [Three-pass protocol](https://en.wikipedia.org/wiki/Three-pass_protocol "Three-pass protocol") - [XTR](https://en.wikipedia.org/wiki/XTR "XTR") - [SQIsign](https://en.wikipedia.org/wiki/SQIsign "SQIsign") - [SLH-DSA (SPHINCS\+)](https://en.wikipedia.org/wiki/SPHINCS+ "SPHINCS+") Theory - [Discrete logarithm cryptography](https://en.wikipedia.org/wiki/Discrete_logarithm#Cryptography "Discrete logarithm") - [Elliptic-curve cryptography](https://en.wikipedia.org/wiki/Elliptic-curve_cryptography "Elliptic-curve cryptography") - [Hash-based cryptography](https://en.wikipedia.org/wiki/Hash-based_cryptography "Hash-based cryptography") - [Lattice-based cryptography](https://en.wikipedia.org/wiki/Lattice-based_cryptography "Lattice-based cryptography") - [Learning with errors](https://en.wikipedia.org/wiki/Learning_with_errors "Learning with errors") - [Non-commutative cryptography](https://en.wikipedia.org/wiki/Non-commutative_cryptography "Non-commutative cryptography") - [RSA problem](https://en.wikipedia.org/wiki/RSA_problem "RSA problem") - [Short integer solution problem](https://en.wikipedia.org/wiki/Short_integer_solution_problem "Short integer solution problem") - [Trapdoor function](https://en.wikipedia.org/wiki/Trapdoor_function "Trapdoor function") - [Tropical cryptography](https://en.wikipedia.org/wiki/Tropical_cryptography "Tropical cryptography") Standardization - [CRYPTREC](https://en.wikipedia.org/wiki/CRYPTREC "CRYPTREC") - [IEEE P1363](https://en.wikipedia.org/wiki/IEEE_P1363 "IEEE P1363") - [NESSIE](https://en.wikipedia.org/wiki/NESSIE "NESSIE") - [NSA Suite B](https://en.wikipedia.org/wiki/NSA_Suite_B_Cryptography "NSA Suite B Cryptography") - [CNSA](https://en.wikipedia.org/wiki/Commercial_National_Security_Algorithm_Suite "Commercial National Security Algorithm Suite") - [Post-Quantum Cryptography](https://en.wikipedia.org/wiki/NIST_Post-Quantum_Cryptography_Standardization "NIST Post-Quantum Cryptography Standardization") Topics - [Digital signature](https://en.wikipedia.org/wiki/Digital_signature "Digital signature") - [OAEP](https://en.wikipedia.org/wiki/Optimal_asymmetric_encryption_padding "Optimal asymmetric encryption padding") - [Fingerprint](https://en.wikipedia.org/wiki/Public_key_fingerprint "Public key fingerprint") - [PKI](https://en.wikipedia.org/wiki/Public_key_infrastructure "Public key infrastructure") - [Web of trust](https://en.wikipedia.org/wiki/Web_of_trust "Web of trust") - [Key size](https://en.wikipedia.org/wiki/Key_size "Key size") - [Identity-based cryptography](https://en.wikipedia.org/wiki/Identity-based_cryptography "Identity-based cryptography") - [Post-quantum cryptography](https://en.wikipedia.org/wiki/Post-quantum_cryptography "Post-quantum cryptography") - [OpenPGP card](https://en.wikipedia.org/wiki/OpenPGP_card "OpenPGP card")

- [v](https://en.wikipedia.org/wiki/Template:Cryptography "Template:Cryptography") - [t](https://en.wikipedia.org/wiki/Template_talk:Cryptography "Template talk:Cryptography") - [e](https://en.wikipedia.org/wiki/Special:EditPage/Template:Cryptography "Special:EditPage/Template:Cryptography") [Cryptography](https://en.wikipedia.org/wiki/Cryptography "Cryptography") General - [History of cryptography](https://en.wikipedia.org/wiki/History_of_cryptography "History of cryptography") - [Outline of cryptography](https://en.wikipedia.org/wiki/Outline_of_cryptography "Outline of cryptography") - [Classical cipher](https://en.wikipedia.org/wiki/Classical_cipher "Classical cipher") - [Cryptographic protocol](https://en.wikipedia.org/wiki/Cryptographic_protocol "Cryptographic protocol") - [Authentication protocol](https://en.wikipedia.org/wiki/Authentication_protocol "Authentication protocol") - [Cryptographic primitive](https://en.wikipedia.org/wiki/Cryptographic_primitive "Cryptographic primitive") - [Cryptanalysis](https://en.wikipedia.org/wiki/Cryptanalysis "Cryptanalysis") - [Cryptocurrency](https://en.wikipedia.org/wiki/Cryptocurrency "Cryptocurrency") - [Cryptosystem](https://en.wikipedia.org/wiki/Cryptosystem "Cryptosystem") - [Cryptographic nonce](https://en.wikipedia.org/wiki/Cryptographic_nonce "Cryptographic nonce") - [Cryptovirology](https://en.wikipedia.org/wiki/Cryptovirology "Cryptovirology") - [Hash function](https://en.wikipedia.org/wiki/Hash_function "Hash function") - [Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function "Cryptographic hash function") - [Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function "Key derivation function") - [Secure Hash Algorithms](https://en.wikipedia.org/wiki/Secure_Hash_Algorithms "Secure Hash Algorithms") - [Digital signature](https://en.wikipedia.org/wiki/Digital_signature "Digital signature") - [Kleptography](https://en.wikipedia.org/wiki/Kleptography "Kleptography") - [Key (cryptography)](https://en.wikipedia.org/wiki/Key_\(cryptography\) "Key (cryptography)") - [Key exchange](https://en.wikipedia.org/wiki/Key_exchange "Key exchange") - [Key generator](https://en.wikipedia.org/wiki/Key_generator "Key generator") - [Key schedule](https://en.wikipedia.org/wiki/Key_schedule "Key schedule") - [Key stretching](https://en.wikipedia.org/wiki/Key_stretching "Key stretching") - [Keygen](https://en.wikipedia.org/wiki/Keygen "Keygen") - [Machines](https://en.wikipedia.org/wiki/Template:Cryptography_machines "Template:Cryptography machines") - [Ransomware](https://en.wikipedia.org/wiki/Ransomware "Ransomware") - [Random number generation](https://en.wikipedia.org/wiki/Random_number_generation "Random number generation") - [Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator "Cryptographically secure pseudorandom number generator") (CSPRNG) - [Pseudorandom noise](https://en.wikipedia.org/wiki/Pseudorandom_noise "Pseudorandom noise") (PRN) - [Secure channel](https://en.wikipedia.org/wiki/Secure_channel "Secure channel") - [Insecure channel](https://en.wikipedia.org/wiki/Insecure_channel "Insecure channel") - [Subliminal channel](https://en.wikipedia.org/wiki/Subliminal_channel "Subliminal channel") - [Encryption](https://en.wikipedia.org/wiki/Encryption "Encryption") - [Decryption](https://en.wikipedia.org/wiki/Decryption "Decryption") - [End-to-end encryption](https://en.wikipedia.org/wiki/End-to-end_encryption "End-to-end encryption") - [Harvest now, decrypt later](https://en.wikipedia.org/wiki/Harvest_now,_decrypt_later "Harvest now, decrypt later") - [Information-theoretic security](https://en.wikipedia.org/wiki/Information-theoretic_security "Information-theoretic security") - [Plaintext](https://en.wikipedia.org/wiki/Plaintext "Plaintext") - [Codetext](https://en.wikipedia.org/wiki/Codetext "Codetext") - [Ciphertext](https://en.wikipedia.org/wiki/Ciphertext "Ciphertext") - [Shared secret](https://en.wikipedia.org/wiki/Shared_secret "Shared secret") - [Trapdoor function](https://en.wikipedia.org/wiki/Trapdoor_function "Trapdoor function") - [Trusted timestamping](https://en.wikipedia.org/wiki/Trusted_timestamping "Trusted timestamping") - [Key-based routing](https://en.wikipedia.org/wiki/Key-based_routing "Key-based routing") - [Onion routing](https://en.wikipedia.org/wiki/Onion_routing "Onion routing") - [Garlic routing](https://en.wikipedia.org/wiki/Garlic_routing "Garlic routing") - [Kademlia](https://en.wikipedia.org/wiki/Kademlia "Kademlia") - [Mix network](https://en.wikipedia.org/wiki/Mix_network "Mix network") Mathematics - [Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function "Cryptographic hash function") - [Block cipher](https://en.wikipedia.org/wiki/Block_cipher "Block cipher") - [Stream cipher](https://en.wikipedia.org/wiki/Stream_cipher "Stream cipher") - [Symmetric-key algorithm](https://en.wikipedia.org/wiki/Symmetric-key_algorithm "Symmetric-key algorithm") - [Authenticated encryption](https://en.wikipedia.org/wiki/Authenticated_encryption "Authenticated encryption") - [Public-key cryptography](https://en.wikipedia.org/wiki/Public-key_cryptography "Public-key cryptography") - [Quantum key distribution](https://en.wikipedia.org/wiki/Quantum_key_distribution "Quantum key distribution") - [Quantum cryptography](https://en.wikipedia.org/wiki/Quantum_cryptography "Quantum cryptography") - [Post-quantum cryptography](https://en.wikipedia.org/wiki/Post-quantum_cryptography "Post-quantum cryptography") - [Message authentication code](https://en.wikipedia.org/wiki/Message_authentication_code "Message authentication code") - [Random numbers](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator "Cryptographically secure pseudorandom number generator") - [Steganography](https://en.wikipedia.org/wiki/Steganography "Steganography") - ![](//thumb.wikimedia.org/wikipedia/en/thumb/9/96/Symbol_category_class.svg/20px-Symbol_category_class.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail) [Category](https://en.wikipedia.org/wiki/Category:Cryptography "Category:Cryptography")

- [v](https://en.wikipedia.org/wiki/Template:Bitcoin "Template:Bitcoin") - [t](https://en.wikipedia.org/wiki/Template_talk:Bitcoin "Template talk:Bitcoin") - [e](https://en.wikipedia.org/wiki/Special:EditPage/Template:Bitcoin "Special:EditPage/Template:Bitcoin") [Bitcoin](https://en.wikipedia.org/wiki/Bitcoin "Bitcoin")

- [History](https://en.wikipedia.org/wiki/History_of_bitcoin "History of bitcoin") - [Economics](https://en.wikipedia.org/wiki/Economics_of_bitcoin "Economics of bitcoin") - [Politics](https://en.wikipedia.org/wiki/Bitcoin_and_politics "Bitcoin and politics") - [Legal status](https://en.wikipedia.org/wiki/Legality_of_bitcoin_by_country_or_territory "Legality of bitcoin by country or territory") - [Environmental effects](https://en.wikipedia.org/wiki/Environmental_effects_of_bitcoin "Environmental effects of bitcoin")

People | - [Gavin Andresen](https://en.wikipedia.org/wiki/Gavin_Andresen "Gavin Andresen") - [Andreas Antonopoulos](https://en.wikipedia.org/wiki/Andreas_Antonopoulos "Andreas Antonopoulos") - [Brian Armstrong](https://en.wikipedia.org/wiki/Brian_Armstrong_\(CEO\) "Brian Armstrong (CEO)") - [Adam Back](https://en.wikipedia.org/wiki/Adam_Back "Adam Back") - [Vitalik Buterin](https://en.wikipedia.org/wiki/Vitalik_Buterin "Vitalik Buterin") - [Wences Casares](https://en.wikipedia.org/wiki/Wences_Casares "Wences Casares") - [Luke Dashjr](https://en.wikipedia.org/wiki/Luke_Dashjr "Luke Dashjr") - [Wei Dai](https://en.wikipedia.org/wiki/Wei_Dai "Wei Dai") - [Tim Draper](https://en.wikipedia.org/wiki/Tim_Draper "Tim Draper") - [Hal Finney](https://en.wikipedia.org/wiki/Hal_Finney_\(computer_scientist\) "Hal Finney (computer scientist)") - [Mark Karpelès](https://en.wikipedia.org/wiki/Mark_Karpelès "Mark Karpelès") - [Dave Kleiman](https://en.wikipedia.org/wiki/Dave_Kleiman "Dave Kleiman") - [Dadvan Yousuf](https://en.wikipedia.org/wiki/Dadvan_Yousuf "Dadvan Yousuf") - [Satoshi Nakamoto](https://en.wikipedia.org/wiki/Satoshi_Nakamoto "Satoshi Nakamoto") - [Keonne Rodriguez](https://en.wikipedia.org/wiki/Keonne_Rodriguez "Keonne Rodriguez") - [Charlie Shrem](https://en.wikipedia.org/wiki/Charlie_Shrem "Charlie Shrem") - [Nick Szabo](https://en.wikipedia.org/wiki/Nick_Szabo "Nick Szabo") - [Zhimin Qian](https://en.wikipedia.org/wiki/Qian_Zhimin_\(criminal\) "Qian Zhimin (criminal)") - [Ross Ulbricht](https://en.wikipedia.org/wiki/Ross_Ulbricht "Ross Ulbricht") - [Roger Ver](https://en.wikipedia.org/wiki/Roger_Ver "Roger Ver") - [Erik Voorhees](https://en.wikipedia.org/wiki/Erik_Voorhees "Erik Voorhees") - [Paolo Ardoino](https://en.wikipedia.org/wiki/Paolo_Ardoino "Paolo Ardoino") - [Cody Wilson](https://en.wikipedia.org/wiki/Cody_Wilson "Cody Wilson") - [Cameron Winklevoss](https://en.wikipedia.org/wiki/Cameron_Winklevoss "Cameron Winklevoss") - [Tyler Winklevoss](https://en.wikipedia.org/wiki/Tyler_Winklevoss "Tyler Winklevoss") - [Craig Wright](https://en.wikipedia.org/wiki/Craig_Steven_Wright "Craig Steven Wright") - [Jihan Wu](https://en.wikipedia.org/wiki/Jihan_Wu "Jihan Wu") | [![](//thumb.wikimedia.org/wikipedia/commons/thumb/4/46/Bitcoin.svg/120px-Bitcoin.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)](https://en.wikipedia.org/wiki/File:Bitcoin.svg)

Lists | - [List of bitcoin companies](https://en.wikipedia.org/wiki/List_of_bitcoin_companies "List of bitcoin companies") - [List of bitcoin forks](https://en.wikipedia.org/wiki/List_of_bitcoin_forks "List of bitcoin forks") - [List of bitcoin organizations](https://en.wikipedia.org/wiki/List_of_bitcoin_organizations "List of bitcoin organizations") - [List of people in blockchain technology](https://en.wikipedia.org/wiki/List_of_people_in_blockchain_technology "List of people in blockchain technology")

Technologies | - [Bitcoin network](https://en.wikipedia.org/wiki/Bitcoin_network "Bitcoin network") - [Blockchain](https://en.wikipedia.org/wiki/Blockchain "Blockchain") - [Cryptocurrency](https://en.wikipedia.org/wiki/Cryptocurrency "Cryptocurrency") - [Cryptocurrency wallet](https://en.wikipedia.org/wiki/Cryptocurrency_wallet "Cryptocurrency wallet") - [Bitcoin ATM](https://en.wikipedia.org/wiki/Bitcoin_ATM "Bitcoin ATM") - [ECDSA](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) - [Lightning Network](https://en.wikipedia.org/wiki/Lightning_Network "Lightning Network") - [P2P](https://en.wikipedia.org/wiki/Peer-to-peer "Peer-to-peer") - [Proof of work](https://en.wikipedia.org/wiki/Proof_of_work "Proof of work") - [SegWit](https://en.wikipedia.org/wiki/SegWit "SegWit") - [SHA-2](https://en.wikipedia.org/wiki/SHA-2 "SHA-2")

[Forks](https://en.wikipedia.org/wiki/List_of_bitcoin_forks "List of bitcoin forks") | Client - [Bitcoin Unlimited](https://en.wikipedia.org/wiki/Bitcoin_Unlimited "Bitcoin Unlimited") Currency - [Bitcoin Cash](https://en.wikipedia.org/wiki/Bitcoin_Cash "Bitcoin Cash") - [Bitcoin Gold](https://en.wikipedia.org/wiki/Bitcoin_Gold "Bitcoin Gold") - [Bitcoin Satoshi Vision](https://en.wikipedia.org/wiki/Bitcoin_Satoshi_Vision "Bitcoin Satoshi Vision")

History | - [Bitcoin scalability problem](https://en.wikipedia.org/wiki/Bitcoin_scalability_problem "Bitcoin scalability problem") - [History of bitcoin](https://en.wikipedia.org/wiki/History_of_bitcoin "History of bitcoin") - [2013 Bitcoin buried in Newport landfill](https://en.wikipedia.org/wiki/Bitcoin_buried_in_Newport_landfill "Bitcoin buried in Newport landfill") - [2018 cryptocurrency crash](https://en.wikipedia.org/wiki/Cryptocurrency_bubble "Cryptocurrency bubble") - [2018 Bitcoin bomb threats](https://en.wikipedia.org/wiki/2018_Bitcoin_bomb_threats "2018 Bitcoin bomb threats") - [2020 Twitter account hijacking](https://en.wikipedia.org/wiki/2020_Twitter_account_hijacking "2020 Twitter account hijacking")

Movies | - *[The Rise and Rise of Bitcoin](https://en.wikipedia.org/wiki/The_Rise_and_Rise_of_Bitcoin "The Rise and Rise of Bitcoin")* (2014 film) - *[Deep Web](https://en.wikipedia.org/wiki/Deep_Web_\(film\) "Deep Web (film)")* (2015 film)

Legal entities (not exchanges) | - [Bitcoin Foundation](https://en.wikipedia.org/wiki/Bitcoin_Foundation "Bitcoin Foundation") - *[Bitcoin Magazine](https://en.wikipedia.org/wiki/Bitcoin_Magazine "Bitcoin Magazine")* - [BitGo](https://en.wikipedia.org/wiki/BitGo "BitGo") - [Bitmain](https://en.wikipedia.org/wiki/Bitmain "Bitmain") - [Canaan Creative](https://en.wikipedia.org/wiki/Canaan_Creative "Canaan Creative") - [CoinDesk](https://en.wikipedia.org/wiki/CoinDesk "CoinDesk") - [GHash.io](https://en.wikipedia.org/wiki/GHash.io "GHash.io") - [Nuri](https://en.wikipedia.org/wiki/Nuri_\(company\) "Nuri (company)") - [Strategy](https://en.wikipedia.org/wiki/MicroStrategy "MicroStrategy")

[Bitcoin in El Salvador](https://en.wikipedia.org/wiki/Bitcoin_in_El_Salvador "Bitcoin in El Salvador") | - [Bitcoin Law](https://en.wikipedia.org/wiki/Bitcoin_Law "Bitcoin Law") - [Bitcoin Beach](https://en.wikipedia.org/wiki/El_Zonte "El Zonte") - [Bitcoin City](https://en.wikipedia.org/wiki/Bitcoin_City "Bitcoin City")

- ![](//thumb.wikimedia.org/wikipedia/en/thumb/9/96/Symbol_category_class.svg/20px-Symbol_category_class.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail) [Category](https://en.wikipedia.org/wiki/Category:Bitcoin "Category:Bitcoin") - [![](//thumb.wikimedia.org/wikipedia/en/thumb/4/4a/Commons-logo.svg/20px-Commons-logo.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)](https://en.wikipedia.org/wiki/File:Commons-logo.svg "Commons page") [Commons](https://commons.wikimedia.org/wiki/Category:Bitcoin "commons:Category:Bitcoin")

Retrieved from "[https://en.wikipedia.org/w/index.php?title=Elliptic\_Curve\_Digital\_Signature\_Algorithm&oldid=1391288360](https://en.wikipedia.org/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&oldid=1391288360)"

[Categories](/wiki/Help:Category "Help:Category"):

- [Public-key cryptography](/wiki/Category:Public-key_cryptography "Category:Public-key cryptography")

- [Elliptic curve cryptography](/wiki/Category:Elliptic_curve_cryptography "Category:Elliptic curve cryptography")

- [Digital signature schemes](/wiki/Category:Digital_signature_schemes "Category:Digital signature schemes")

- [Digital Signature Standard](/wiki/Category:Digital_Signature_Standard "Category:Digital Signature Standard")

Hidden categories:

- [Articles with short description](/wiki/Category:Articles_with_short_description "Category:Articles with short description")

- [Short description is different from Wikidata](/wiki/Category:Short_description_is_different_from_Wikidata "Category:Short description is different from Wikidata")

- [Use mdy dates from April 2012](/wiki/Category:Use_mdy_dates_from_April_2012 "Category:Use mdy dates from April 2012")

- [CS1 errors: deprecated parameters](/wiki/Category:CS1_errors:_deprecated_parameters "Category:CS1 errors: deprecated parameters")

- [Webarchive template wayback links](/wiki/Category:Webarchive_template_wayback_links "Category:Webarchive template wayback links")

- [All articles lacking reliable references](/wiki/Category:All_articles_lacking_reliable_references "Category:All articles lacking reliable references")

- [Articles lacking reliable references from October 2026](/wiki/Category:Articles_lacking_reliable_references_from_October_2026 "Category:Articles lacking reliable references from October 2026")

- [All articles with unsourced statements](/wiki/Category:All_articles_with_unsourced_statements "Category:All articles with unsourced statements")

- [Articles with unsourced statements from March 2026](/wiki/Category:Articles_with_unsourced_statements_from_March_2026 "Category:Articles with unsourced statements from March 2026")

- This page was last edited on 13 December 2026, at 11:45 (UTC).

- Page was rendered with [Parsoid](https://www.mediawiki.org/wiki/Special:MyLanguage/Parsoid "mw:Special:MyLanguage/Parsoid").

- Text is available under the [Creative Commons Attribution-ShareAlike 4\.0 License](https://en.wikipedia.org/wiki/Wikipedia:Text_of_the_Creative_Commons_Attribution-ShareAlike_4.0_International_License); additional terms may apply. By using this site, you agree to the [Terms of Use](https://foundation.wikimedia.org/wiki/Special:MyLanguage/Policy:Terms_of_Use) and [Privacy Policy](https://foundation.wikimedia.org/wiki/Special:MyLanguage/Policy:Privacy_policy). Wikipedia® is a registered trademark of the [Wikimedia Foundation, Inc.](https://wikimediafoundation.org/), a non-profit organization.

- [Privacy policy](https://foundation.wikimedia.org/wiki/Special:MyLanguage/Policy:Privacy_policy)

- [About Wikipedia](/wiki/Wikipedia:About)

- [Disclaimers](/wiki/Wikipedia:General_disclaimer)

- [Contact Wikipedia](//en.wikipedia.org/wiki/Wikipedia:Contact_us)

- [Legal & safety contacts](https://foundation.wikimedia.org/wiki/Special:MyLanguage/Legal:Wikimedia_Foundation_Legal_and_Safety_Contact_Information)

- [Code of Conduct](https://foundation.wikimedia.org/wiki/Special:MyLanguage/Policy:Universal_Code_of_Conduct)

- [Developers](https://developer.wikimedia.org)

- [Statistics](https://stats.wikimedia.org/#/en.wikipedia.org)

- [Cookie statement](https://foundation.wikimedia.org/wiki/Special:MyLanguage/Policy:Cookie_statement)

- [Mobile view](//en.wikipedia.org/w/index.php?title=Elliptic_Curve_Digital_Signature_Algorithm&mobileaction=toggle_view_mobile)

- [![Wikimedia Foundation](/static/images/footer/wikimedia.svg)](https://www.wikimedia.org/)

- [![Powered by MediaWiki](/w/resources/assets/mediawiki_compact.svg)](https://www.mediawiki.org/)

Search
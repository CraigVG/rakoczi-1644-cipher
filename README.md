# George I Rákóczi to Queen Christina, Sárospatak, 22 February 1644

George I Rákóczi, Prince of Transylvania, asks Queen Christina of Sweden to send 136,000 imperial thalers and 3,000 infantry and to include him in negotiations for a general peace. The two amounts appear in plain figures. The cipher identifies the currency, the troops and what Rákóczi asks the queen to do.

**Read in part.** This edition counts 91 of 120 encrypted words as sure (75.83%). Eleven are probable, fourteen require editorial restoration and four remain unresolved. The Latin and English mark all three kinds of hole. [Latin reading](reading_la.md) · [English translation](translation_en.md) · [Word-by-word count](words.tsv)

**Archived:** [doi:10.5281/zenodo.24962241](https://doi.org/10.5281/zenodo.24962241) (version 1.0.0; all versions: [doi:10.5281/zenodo.24962240](https://doi.org/10.5281/zenodo.24962240)).

## Historical setting

Rákóczi reports that he has arrived safely at Sárospatak. In clear Latin he says that the province beyond the Tisza has come under his control without bloodshed, apart from one fortress. In cipher he describes the emperor levying troops and reminds Christina of an earlier agreement. A November 1643 undertaking specifies 100,000 thalers and a further 36,000 conditional on Ottoman consent. A January letter to Torstensson repeats the terms. [Szilágyi, document LIV](https://real-eod.mtak.hu/2834/1/1_MHHD_Okmanytarak_Diplomataria_21.pdf#page=122) · [Wibling, p. 610](https://real-j.mtak.hu/4100/1/MagyarTortenelmiTar_1892_40_3_15.pdf#page=614)

## Recovery and evidence

The surviving *Rakocy Clavis* assigns several signs to each letter and numbers to whole words or phrases. The writer added endings above the word codes. Thus 60 42 63 spells *cum*. Code 1916 supplies *pedites* and the raised *ibus* gives *peditibus*. The transcription retains every sign, including the apparently corrupt sequences. No sign has been discarded as a null. [Manuscript transcription](transcription.txt) · [Operative key entries](key.tsv) · [Decryption before editorial repairs](decryption.txt)

Two passes over the cipher were fixed before the transcriber opened the key facsimile. The second pass revised the first, changing four signs and one superscript. The key’s identity, two catalogue readings and a January reference to the infantry were already known. For the language test, the alphabet transcribed from the key was held fixed and the four positions cited in the catalogue were excluded. On each pass, the decoded runs had a higher Latin three-letter sequence score than all 1,999 shuffles of the same letters at the same run lengths. This tests the letter sequences. The word count also depends on handwriting, word division and the choice of inflection. [Two pre-key passes](transcription_passes.tsv) · [Alphabet used in the test](alphabet_for_test.tsv)

Each encrypted word occurrence counts once. A code for two words counts twice. Clear prose and the two clear figures are excluded. A partly supplied word counts as a whole hole. At slots 172–178 the signs spell *ne cepto*, “lest, in the undertaking begun …”. At slot 171 the count accepts *providere* from the *providentia* entry and the raised *re*. Counting that word as probable gives 90/120 (75.00%). Cyphersolver’s threshold for “read” is 114/120. [Word decisions](words.tsv) · [Cyphersolver record](https://github.com/dbourdeau/cyphersolver/issues/1407)

## Sources and prior publication

Dan Bourdeau’s Cyphersolver catalogue had already identified the key and illustrated it with *cum* and the code for letters of full powers. Bourdeau recorded Craig Vander Galien’s February-letter reading alongside an independent reading by **minimumnz**. Both recover the requests for aid and peace. At slot 342 Vander Galien reads 50, giving *nosque*. The other reading has 20, giving *nosqae*. The readers also differ over whether D before *generali* is a cipher sign or an abbreviation for *Domino*. The fold obscures three word endings. [Catalogue 4022](https://cyphersolver.com/solve/4022.html) · [Bourdeau’s comparison](https://github.com/dbourdeau/cyphersolver/pull/1443) · [Independent reading](https://github.com/dbourdeau/cyphersolver/pull/1435)

The 1975 calendar lists the letter as enciphered. Searches of Ötvös (1848), Szilágyi (1873, 1874) and Wibling (1892) located related correspondence but yielded no continuous reading of this dispatch. Two archival witnesses could still change the text or its publication history. [Manuscript, comparanda and rights](SOURCES_AND_RIGHTS.md)

## Reproduce the edition

Run `python3 code/reproduce.py` from a fresh clone. It applies the key to every sign, compares the two pre-key transcriptions and checks the word divisions and uncertainty marks against the continuous Latin. It works offline with the Python standard library.

To repeat the shuffle test, run `python3 code/check_shuffle.py`. It downloads two public Latin training texts from Universal Dependencies, verifies their checksums and scores the original and shuffled sequences.

## AI disclosure

AI tools assisted with manuscript transcription, key application, Latin and English readings, and comparison against the scans and other editions. Craig Vander Galien directed the work and takes responsibility for this edition.

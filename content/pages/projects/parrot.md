title: PARROT
picture: projects/parrot.jpg
finished: false
type: general
description: PARROT is a public benchmark for pathology assistant robustness to prompt rewording.
template: project-single
groups: diag, pathology
default_group: pathology
people: Sebastiaan Ram, Geert Litjens, Giulia Corso, Gonzalo de Toro, Maeve van den Aakster

## Background
Vision-language models in pathology can answer diagnostic questions about tissue images, and are increasingly proposed as assistants for pathologists. Recent studies show that their answers depend on how a question is worded: rewording the same question can change the answer for the same patient. Pathologists phrase the same question in many different ways, so this prompt sensitivity limits how far these models can be trusted in clinical practice. Strategies to reduce prompt sensitivity have been proposed for general models, but it is unknown to what extent they translate to pathology.

## Aim
PARROT (Pathology Assistant Robustness to Rephrasing Of quesTions) aims to build a public benchmark that measures how robust pathology assistants are to rewording of prompts, and to use it to compare strategies that make these models more robust. The benchmark builds on DALPHIN and will be run as an open challenge, so that groups can test their own approaches against the same set of questions.

## Funding
PARROT is part of the ANTONI project, funded by the Ammodo Science Award.
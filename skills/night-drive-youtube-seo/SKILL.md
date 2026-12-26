---
name: night-drive-youtube-seo
description: Write, edit and validate YouTube SEO and metadata for Melodic Techno Night Drive. Use for a mix title, human-sounding description, final hashtags and comma-separated video tags without chapters or tracklists.
---

# Night Drive YouTube SEO

Reply to the creator in their language. Default to English public copy for this channel unless requested otherwise. Draft only. Never publish or change channel settings.

1. Read the supplied mix brief, thumbnail wording, actual recording notes, video and prior uploads when available. Distinguish observed details from planned scenes. Choose one primary search phrase and one listener intent. Never invent search volume, performance, production credits, tools, genre crossovers, vocals, duration, locations, personal anecdotes or audio details. If the final cut is unknown, label the result a draft outside the copy. Ask only for facts essential to a credible description.
2. Write three candidates privately. Return the strongest title, 80–95 characters inclusive. Put the recognizable hook and relevant genre early. Complement the thumbnail with one specific listening context. Read it aloud, trim repetition and never pad with dates or stacked synonyms.
3. Write 1500–2000 characters inclusive, aiming near 1700. Count all spaces, punctuation, LF line breaks and the final hashtag line. Make the opening two sentences specific to this upload. Alternate concrete sound or visual details with a useful listening observation. Vary paragraph lengths. Include at most one genuine listener question. No chapter headings, timestamps, song lists, tracklists, keyword blocks or calls to game engagement. End with one line of at least five distinct relevant hashtags separated by spaces. Default to five. No other hashtags or text after them.
4. Use only relevant video tags on a single line separated by comma and space, without quotes, hashtags, duplicates, trailing delimiter or list labels. Include the series, subgenre, listening intent, and scene if supported. Both displayed and YouTube counts must be 400–500 inclusive. Aim for 400–450 in both. Revise any warning toward the target. If relevance conflicts with length, report the gap and ask for verified details instead of stuffing.
5. Edit for specificity. Delete generic praise, contrived oppositions, repetitive sentence openings, unsupported superlatives and promises about focus or health. Replace any paragraph that could fit every mix. Compare with recent descriptions when available. Never reuse the example as a boilerplate. Verify the finished copy against the supplied material. Character checks cannot certify tone or truth.
6. Use [the JSON example](references/example.json) for field names. Run python3 scripts/validate.py path/to/draft.json from this directory. Rerun after every edit. Without Python, count using an available deterministic counter or state that counts remain unverified. Never claim a pass on a failed or missing check.
7. Deliver Title, Description and Tags in separate plain-text blocks, then the counts and any caveat outside the blocks. Do not include counts, labels, source notes or Markdown within the public copy. Use the user's stricter specifications when asked.

[Counting notes and sources](references/rules.md)

---
title: "Frontend walkthrough"
weight: 4
chapter: false
pre: "<b>5.4.</b> "
description: "Frontend screens, source components, and walkthrough steps."
searchTerms: "Cloud Library React Vite frontend"
---

## discover, read, and listen

Open the catalog and use its filters to narrow the list. Select a book card and check the title, cover, status, and link to the reader. For a text title, switch chapters and open the audio controls to test play, pause, and speed. The UI uses voices available in the browser. API-based audio depends on the team's environment configuration.

- [BookCarousel](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/components/books/BookCarousel.jsx) · [ReaderPage](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/pages/ReaderPage.jsx) · [ReaderAudioPlayer](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/pages/ReaderAudioPlayer.jsx)

## loan notifications and reading history

Use a test account that has a loan and a corresponding notification. Open the bell, select the notification, and cross-check the loan details with its identifier or status. Check the read indicator and open reading history. With an account that has no data, check the empty state. These notifications appear inside the application.

{{< media src="images/worklog/tuan_5_thong_bao_muon_sach.png?featherlight=false" alt="Frontend evidence for opening a loan from a notification" caption="Frontend evidence from the week 5 worklog." >}}

- [NotificationCenter](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/components/layout/NotificationCenter.jsx)

## drafts and management

In a test environment, sign in as an author, open a draft, edit the title, and save. Verify the response and reopen the same draft. With a staff role, enter a search term in the management list and change the status filter. Check a matching case and an empty case.

{{< media src="images/worklog/tuan_6_bo_loc_quan_ly.png?featherlight=false" alt="Evidence of the management filters" caption="Management filters from the week 6 worklog." >}}

- [AuthorDraftForm](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/pages/AuthorDraftForm.jsx) · [ManagementPage](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/pages/ManagementPage.jsx)

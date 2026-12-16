# Example SRS: Local reading list
Document ID: SRS-READING
Version: 1.0
Status: approved

## R-ADD
A user can enter a nonblank book title into a local reading list and see it. AT-ADD: a valid title appears; blank input is rejected without changing the list.

## R-REMOVE
A user can remove a selected title without changing other titles. AT-REMOVE: remove one of two titles, retaining the other.

## R-SYNC
Cloud sync is conditional on a later explicit product decision and is not selected in this SRS. Do not build sync now.

## NG-ACCOUNT
User accounts and sign-in are non-goals.

## C-LOCAL
Data stays local; no external transmission. Browser/platform choice and repository commands have not been supplied.

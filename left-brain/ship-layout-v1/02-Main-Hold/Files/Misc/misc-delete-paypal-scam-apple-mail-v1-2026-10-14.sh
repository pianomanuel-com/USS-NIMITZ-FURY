#!/bin/bash
# Delete the $260.95 PayPal invoice scam (sender: abubaka13473@gmail.com)
# from Apple Mail Junk on Robert's Mac. Run in Terminal on the Mac.
# Step 1 only LISTS matches (safe). Step 2 deletes them (moves to Trash).
# If macOS asks for Automation permission for Terminal -> Mail, tap Allow.

echo "=== STEP 1: find the scam message (read-only) ==="
osascript -e 'tell application "Mail"
	set out to ""
	repeat with a in accounts
		repeat with mb in (mailboxes of a)
			set n to name of mb
			if n is "Junk" or n is "Junk E-mail" or n contains "Junk" or n is "Spam" then
				set found to (every message of mb whose sender contains "abubaka13473@gmail.com")
				repeat with m in found
					set out to out & ((subject of m as string) & "  |  " & (sender of m as string) & "  |  " & (date received of m as string) & linefeed)
				end repeat
			end if
		end repeat
	end repeat
	if out is "" then set out to "No matching messages found in any Junk mailbox."
	return out
end tell'

echo ""
echo "=== STEP 2: delete matches (only if Step 1 showed the scam) ==="
echo "Uncomment the block below (remove the leading '# ') to actually delete,"
echo "or delete the message by hand in Apple Mail > Junk."
# osascript -e 'tell application "Mail"
# 	repeat with a in accounts
# 		repeat with mb in (mailboxes of a)
# 			set n to name of mb
# 			if n is "Junk" or n is "Junk E-mail" or n contains "Junk" or n is "Spam" then
# 				delete (every message of mb whose sender contains "abubaka13473@gmail.com")
# 			end if
# 		end repeat
# 	end repeat
# end tell'
# echo "Deleted. Check Apple Mail Trash if you want it gone for good."

from contextlib import contextmanager

import pythoncom
import win32com.client


@contextmanager
def _outlook_namespace():
    pythoncom.CoInitialize()
    try:
        yield win32com.client.Dispatch("Outlook.Application").GetNamespace("MAPI")
    finally:
        pythoncom.CoUninitialize()


#from fastmcp import FastMCP
#
#mcp = FastMCP("Outlook Email Review")
#
#@mcp.tool()
def list_drafts_in_outlook() -> dict:
    """
    Lists all the drafts in the mailbox
    For each draft the recipients, CC, and subject are returned.
    The key, is the number of the draft (messsage_number), that can be used with _____ to view and edit the draft
    
    For example:
    
    list_drafts_in_outlook() returns:
    {0: {'To': 'Jane Doe',
         'CC': 'John Dow',
         'Subject': 'Foo Bar'
         }
    }
    
    get_draft(0) -> will return the text typed by the user
    
    update_draft(0, "Hello Jane, Foo Bar") -> will update the draft text
    
    Returns:
        dict: All the drafts in the mailbox
    """
    
    try:
        with _outlook_namespace() as outlook:
            inbox = outlook.GetDefaultFolder(16) # 5 for sent
            messages = inbox.Items

            draft_summary = {}
            for i, message in enumerate(messages):
                draft_summary[i] = {
                    "To" : message.To,
                    "CC" : message.CC,
                    'Subject' : message.subject
                }

        return draft_summary
    except Exception as e:
        return {"error": f"Failed to list draft mailbox: {e}"}
    
#@mcp.tool()
def get_draft(message_number: int) -> str:
    """
    Gets the draft text for requests draft message number from list_drafts_in_outlook

    Args:
        message_number (int): draft message number from list_drafts_in_outlook

    Returns:
        str: the draft text
    """
    try:
        with _outlook_namespace() as outlook:
            inbox = outlook.GetDefaultFolder(16) # 5 for sent
            messages = inbox.Items
            message_body = messages[message_number].body
            return message_body.split("\r\nThanks,\r\nAnthony Cutajar")[0] # Only return the users draft, not the entire chain
    
    except Exception as e:
        return f"Failed to get draft: {e}"
    

#@mcp.tool()
def update_draft(message_number: int, new_text: str):
    """
    Replaces the draft text (from get_draft()) for the message_number from list_drafts_in_outlook()

    Args:
        message_number (int): the message_number from list_drafts_in_outlook()
        new_text (str): new text to replace the draft text from get_draft()

    """
    
    try:
        with _outlook_namespace() as outlook:
            inbox = outlook.GetDefaultFolder(16) # 5 for sent
            messages = inbox.Items
            message = messages[message_number]
            message.Display()  # Opens the Inspector, needed for WordEditor
            editor = message.GetInspector.WordEditor

            footer = editor.Content.Duplicate
            find = footer.Find
            find.ClearFormatting()
            find.Text = "Thanks,"
            find.Forward = True
            find.Wrap = 0  # Stop at the end of the document

            if not find.Execute():
                raise ValueError("Could not find the signature; draft was not changed.")

            following_text = editor.Range(
                footer.End, min(footer.End + 80, editor.Content.End)
            ).Text
            if "Anthony Cutajar" not in following_text:
                raise ValueError("Found 'Thanks,' but not the expected signature; draft was not changed.")

            # Replace everything before the signature. Word uses \r for paragraph breaks.
            replacement = new_text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", "\r")
            editor.Range(editor.Content.Start, footer.Start).Text = replacement + "\r\r"

            message.Save()
    except Exception as e:
        print(f"Failed to update draft: {e}")
    
    
#if __name__ == "__main__":
#    mcp.run()
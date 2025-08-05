import pydantic
import typing
import typing_extensions


class V2NotesCreateBodyData(typing_extensions.TypedDict):
    """
    V2NotesCreateBodyData
    """

    content: typing_extensions.Required[str]
    """
    The main content of the note, formatted according to the value provided in the `format` field. Use `\n` for line breaks in `plaintext`. For `markdown`, utilize the supported syntax elements to structure and style your note.
    """

    created_at: typing_extensions.NotRequired[str]
    """
    `created_at` will default to the current time. However, if you wish to backdate a note for migration or other purposes, you can override with a custom `created_at` value. Note that dates before 1970 or in the future are not allowed.
    """

    format: typing_extensions.Required[
        typing_extensions.Literal["markdown", "plaintext"]
    ]
    """
    Specify the format for the note's content. Choose from:
    - `plaintext`: Standard text format where `\n` signifies a new line.
    - `markdown`: Enables rich text formatting using a subset of Markdown syntax:
      - **Headings**: Levels 1-3 (`#`, `##`, `###`).
      - **Lists**: Unordered (`-`, `*`, `+`) and ordered (`1.`, `2.`).
      - **Text styles**: Bold (`**bold**` or `__bold__`), italic (`*italic*` or `_italic_`), strikethrough (`~~strikethrough~~`), and highlight (`==highlighted==`).
      - **Links**: Standard Markdown links (`[link text](https://example.com)`).
    
      *Note: While the Attio interface supports image embeds, they cannot currently be added or retrieved via the API's markdown format.*
    """

    parent_object: typing_extensions.Required[str]
    """
    The ID or slug of the parent object the note belongs to.
    """

    parent_record_id: typing_extensions.Required[str]
    """
    The ID of the parent record the note belongs to.
    """

    title: typing_extensions.Required[str]
    """
    The note title. The title is plaintext only and has no formatting.
    """


class _SerializerV2NotesCreateBodyData(pydantic.BaseModel):
    """
    Serializer for V2NotesCreateBodyData handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    content: str = pydantic.Field(
        alias="content",
    )
    created_at: typing.Optional[str] = pydantic.Field(alias="created_at", default=None)
    format: typing_extensions.Literal["markdown", "plaintext"] = pydantic.Field(
        alias="format",
    )
    parent_object: str = pydantic.Field(
        alias="parent_object",
    )
    parent_record_id: str = pydantic.Field(
        alias="parent_record_id",
    )
    title: str = pydantic.Field(
        alias="title",
    )

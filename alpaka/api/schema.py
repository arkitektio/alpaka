import builtins
from alpaka.traits import ChatResponseTraits
from datetime import datetime
from enum import Enum
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from rath.task import TaskLike
from typing import Annotated, Any, AsyncIterator, ClassVar, Iterable, Iterator, Literal

class GraphQLDefault:
    """Records a GraphQL field schema default value. The client omits the field so the server applies its own default; this preserves the value for introspection."""

    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return 'GraphQLDefault(' + repr(self.value) + ')'

class UnsetType:
    """Sentinel for arguments the caller did not provide. Such fields are omitted on serialization so the GraphQL server applies its own default."""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __repr__(self):
        return 'UNSET'

    def __bool__(self):
        return False
UNSET = UnsetType()

class DescriptorOperator(str, Enum):
    """How a descriptor constraint compares the object's value with the stated one. The operators a rekuest port's `requires` and `provides` are written in, with the same meaning."""
    EQUALS = 'EQUALS'
    MATCHES = 'MATCHES'
    NOT_EQUALS = 'NOT_EQUALS'
    GTE = 'GTE'
    LTE = 'LTE'
    EXISTS = 'EXISTS'
    CONTAINS = 'CONTAINS'
    IN = 'IN'
    NOT_IN = 'NOT_IN'
    __str__ = str.__str__

class FeatureType(str, Enum):
    """A capability a model supports"""
    EMBEDDING = 'EMBEDDING'
    CHAT = 'CHAT'
    VISION = 'VISION'
    DECISION = 'DECISION'
    __str__ = str.__str__

class MemoryKind(str, Enum):
    """What a memory is about"""
    USER = 'USER'
    FEEDBACK = 'FEEDBACK'
    PROJECT = 'PROJECT'
    REFERENCE = 'REFERENCE'
    __str__ = str.__str__

class Modality(str, Enum):
    """A modality a model can read or emit"""
    IMAGE = 'IMAGE'
    TEXT = 'TEXT'
    AUDIO = 'AUDIO'
    VIDEO = 'VIDEO'
    __str__ = str.__str__

class Ordering(str, Enum):
    """No documentation"""
    ASC = 'ASC'
    ASC_NULLS_FIRST = 'ASC_NULLS_FIRST'
    ASC_NULLS_LAST = 'ASC_NULLS_LAST'
    DESC = 'DESC'
    DESC_NULLS_FIRST = 'DESC_NULLS_FIRST'
    DESC_NULLS_LAST = 'DESC_NULLS_LAST'
    __str__ = str.__str__

class ProviderKind(str, Enum):
    """The kind of LLM provider"""
    OPENAI = 'OPENAI'
    ANTHROPIC = 'ANTHROPIC'
    GOOGLE = 'GOOGLE'
    COHERE = 'COHERE'
    MISTRAL = 'MISTRAL'
    HUGGINGFACE = 'HUGGINGFACE'
    OLLAMA = 'OLLAMA'
    AZURE = 'AZURE'
    AWS = 'AWS'
    VERTEX_AI = 'VERTEX_AI'
    PALM = 'PALM'
    REPLICATE = 'REPLICATE'
    TOGETHER_AI = 'TOGETHER_AI'
    ANYSCALE = 'ANYSCALE'
    FIREWORKS_AI = 'FIREWORKS_AI'
    DEEPINFRA = 'DEEPINFRA'
    PERPLEXITY = 'PERPLEXITY'
    GROQ = 'GROQ'
    CUSTOM = 'CUSTOM'
    UNKNOWN = 'UNKNOWN'
    OPENROUTER = 'OPENROUTER'
    TYPESAFE = 'TYPESAFE'
    OLLAYA = 'OLLAYA'
    __str__ = str.__str__

class Role(str, Enum):
    """The type of the message sender"""
    SYSTEM = 'SYSTEM'
    USER = 'USER'
    ASSISTANT = 'ASSISTANT'
    TOOL = 'TOOL'
    FUNCTION = 'FUNCTION'
    __str__ = str.__str__

class RoomEventKind(str, Enum):
    """What happened in a room"""
    MESSAGE_CREATED = 'MESSAGE_CREATED'
    MESSAGE_UPDATED = 'MESSAGE_UPDATED'
    MESSAGE_FINISHED = 'MESSAGE_FINISHED'
    JOIN = 'JOIN'
    LEAVE = 'LEAVE'
    __str__ = str.__str__

class ThinkingBlockType(str, Enum):
    """The type of the thinking block"""
    THINKING = 'THINKING'
    __str__ = str.__str__

class ToolType(str, Enum):
    """The type of the tool"""
    FUNCTION = 'FUNCTION'
    __str__ = str.__str__

class AddDocumentsToCollectionInput(BaseModel):
    """Documents to add to an existing collection"""
    collection: ID
    documents: tuple['DocumentInput', ...]
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ChatInput(BaseModel):
    """A chat completion request"""
    messages: tuple['ChatMessageInput', ...]
    model: ID | None = None
    tools: tuple['ToolInput', ...] | None = None
    tool_choice: Any | None = Field(validation_alias=AliasChoices('tool_choice', 'toolChoice'), serialization_alias='toolChoice', default=None)
    temperature: float | None = None
    max_tokens: int | None = Field(validation_alias=AliasChoices('max_tokens', 'maxTokens'), serialization_alias='maxTokens', default=None)
    top_p: float | None = Field(validation_alias=AliasChoices('top_p', 'topP'), serialization_alias='topP', default=None)
    frequency_penalty: float | None = Field(validation_alias=AliasChoices('frequency_penalty', 'frequencyPenalty'), serialization_alias='frequencyPenalty', default=None)
    presence_penalty: float | None = Field(validation_alias=AliasChoices('presence_penalty', 'presencePenalty'), serialization_alias='presencePenalty', default=None)
    stop: tuple[str, ...] | None = None
    n: int | None = None
    response_format: Any | None = Field(validation_alias=AliasChoices('response_format', 'responseFormat'), serialization_alias='responseFormat', default=None)
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ChatMessageInput(BaseModel):
    """A chat message input"""
    role: Role
    content: str | None = None
    name: str | None = None
    tool_call_id: str | None = Field(validation_alias=AliasChoices('tool_call_id', 'toolCallId'), serialization_alias='toolCallId', default=None)
    function_call: 'FunctionCallInput | None' = Field(validation_alias=AliasChoices('function_call', 'functionCall'), serialization_alias='functionCall', default=None)
    tool_calls: tuple['ToolCallInput', ...] | None = Field(validation_alias=AliasChoices('tool_calls', 'toolCalls'), serialization_alias='toolCalls', default=None)
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ChromaCollectionFilter(BaseModel):
    """Filter for ChromaCollection"""
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    and_: 'ChromaCollectionFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ChromaCollectionFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ChromaCollectionFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    ids: tuple[ID, ...] | None = None
    search: str | None = Field(default=None, description="Search by name: a case-insensitive substring, or semantic similarity of the query to the collection's name and description. Substring matches rank first, then by similarity; an explicit `ordering` replaces that ranking.")
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered from the stored descriptors, in one indexed query')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ChromaCollectionInput(BaseModel):
    """A collection of documents searchable by string"""
    name: str
    embedder: ID
    description: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ChromaCollectionOrderName(BaseModel):
    """'name' variant of the @oneOf input 'ChromaCollectionOrder'"""
    name: Ordering
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ChromaCollectionOrderCreatedAt(BaseModel):
    """'createdAt' variant of the @oneOf input 'ChromaCollectionOrder'"""
    created_at: Ordering = Field(validation_alias=AliasChoices('created_at', 'createdAt'), serialization_alias='createdAt')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)
ChromaCollectionOrder = ChromaCollectionOrderName | ChromaCollectionOrderCreatedAt

class DescriptorConstraintInput(BaseModel):
    """One constraint on an object's descriptors, in the shape a rekuest port states its `requires` in -- so a picker hands a port's constraints on unchanged. `key` is one of the keys the structure declares (e.g. `@alpaka/provider_kind`); a key it does not declare is refused."""
    key: str = Field(description='The descriptor key, e.g. `@alpaka/provider_kind`')
    operator: DescriptorOperator = Field(description="How the object's value is compared with `value`. MATCHES is equality, as EQUALS is")
    value: Any | None = Field(default=None, description='The value compared against: a number for GTE and LTE, a list for IN and NOT_IN, true or false for EXISTS, the member looked for with CONTAINS')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class DocumentInput(BaseModel):
    """A document to put into the vector database"""
    content: str
    structure: 'StructureInput | None' = None
    id: str | None = None
    metadata: Any | None = None
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class FunctionCallInput(BaseModel):
    """A function call input"""
    name: str
    arguments: str
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class FunctionDefinitionInput(BaseModel):
    """A large language model function defintion"""
    name: str
    description: str | None = None
    parameters: Any | None = None
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ImageInput(BaseModel):
    """The image"""
    model: ID | None = None
    description: str
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class InstructionsInput(BaseModel):
    """Your standing instructions"""
    text: str = Field(description='What every assistant that answers you should follow, as Markdown; empty for none')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class LLMModelFilter(BaseModel):
    """Filter for LLMModel"""
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    and_: 'LLMModelFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'LLMModelFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'LLMModelFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    ids: tuple[ID, ...] | None = None
    search: str | None = None
    input_modalities: tuple[Modality, ...] | None = Field(validation_alias=AliasChoices('input_modalities', 'inputModalities'), serialization_alias='inputModalities', default=None)
    output_modalities: tuple[Modality, ...] | None = Field(validation_alias=AliasChoices('output_modalities', 'outputModalities'), serialization_alias='outputModalities', default=None)
    features: tuple[FeatureType, ...] | None = None
    provider: ID | None = None
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered from the stored descriptors, in one indexed query')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class LLMModelOrderLabel(BaseModel):
    """'label' variant of the @oneOf input 'LLMModelOrder'"""
    label: Ordering
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class LLMModelOrderModelId(BaseModel):
    """'modelId' variant of the @oneOf input 'LLMModelOrder'"""
    model_id: Ordering = Field(validation_alias=AliasChoices('model_id', 'modelId'), serialization_alias='modelId')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)
LLMModelOrder = LLMModelOrderLabel | LLMModelOrderModelId

class MemoryInput(BaseModel):
    """Something to remember about the person who assigned the task"""
    name: str = Field(description='A short slug to find and replace the memory by: `prefers-tiff-exports`')
    description: str = Field(description='One line saying what the memory holds, read in the index every turn')
    content: str = Field(description='The memory itself')
    kind: Annotated[MemoryKind | None, GraphQLDefault('USER')] = Field(default=None, description='What the memory is about')
    'What the memory is about\nDefault: USER'
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class MessageFilter(BaseModel):
    """Message represent the message of an agent on a room"""
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    and_: 'MessageFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'MessageFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'MessageFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    ids: tuple[ID, ...] | None = None
    search: str | None = None
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered from the stored descriptors, in one indexed query')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class MessageOrderCreatedAt(BaseModel):
    """'createdAt' variant of the @oneOf input 'MessageOrder'"""
    created_at: Ordering = Field(validation_alias=AliasChoices('created_at', 'createdAt'), serialization_alias='createdAt')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)
MessageOrder = MessageOrderCreatedAt

class OffsetPaginationInput(BaseModel):
    """No documentation"""
    offset: Annotated[int | None, GraphQLDefault('0')] = None
    'Default: 0'
    limit: int | None = None
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ProviderInput(BaseModel):
    """A large language model to change with"""
    description: str | None = None
    name: str | None = None
    kind: ProviderKind
    api_key: str | None = Field(validation_alias=AliasChoices('api_key', 'apiKey'), serialization_alias='apiKey', default=None)
    api_base: str | None = Field(validation_alias=AliasChoices('api_base', 'apiBase'), serialization_alias='apiBase', default=None)
    additional_config: Any | None = Field(validation_alias=AliasChoices('additional_config', 'additionalConfig'), serialization_alias='additionalConfig', default=None)
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class PullInput(BaseModel):
    """The model to pull, and the provider to pull it into"""
    model_name: str = Field(validation_alias=AliasChoices('model_name', 'modelName'), serialization_alias='modelName')
    provider: ID | None = None
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class QueryInput(BaseModel):
    """A similarity query against a collection"""
    collection: ID
    query_texts: tuple[str, ...] = Field(validation_alias=AliasChoices('query_texts', 'queryTexts'), serialization_alias='queryTexts', description='One or more query texts; the union of their results is returned, deduplicated by document')
    n_results: Annotated[int | None, GraphQLDefault('3')] = Field(validation_alias=AliasChoices('n_results', 'nResults'), serialization_alias='nResults', default=None, description='Results per query text')
    'Results per query text\nDefault: 3'
    where: Any | None = Field(default=None, description='Chroma metadata filter applied to every query')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class RoomFilter(BaseModel):
    """A conversation; embeds its title + description so the room list's ``search`` finds it by topic."""
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    and_: 'RoomFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'RoomFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'RoomFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    ids: tuple[ID, ...] | None = None
    search: str | None = Field(default=None, description="Search by title: a case-insensitive substring, or semantic similarity of the query to the room's title and description. Substring matches rank first, then by similarity; an explicit `ordering` replaces that ranking.")
    talking_about: 'StructureInput | None' = Field(validation_alias=AliasChoices('talking_about', 'talkingAbout'), serialization_alias='talkingAbout', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered from the stored descriptors, in one indexed query')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class RoomOrderCreatedAt(BaseModel):
    """'createdAt' variant of the @oneOf input 'RoomOrder'"""
    created_at: Ordering = Field(validation_alias=AliasChoices('created_at', 'createdAt'), serialization_alias='createdAt')
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class RoomOrderTitle(BaseModel):
    """'title' variant of the @oneOf input 'RoomOrder'"""
    title: Ordering
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class RoomOrderLastMessageAt(BaseModel):
    """By the newest message, or the room's creation when it has none: DESC lists the rooms with recent activity first"""
    last_message_at: Ordering = Field(validation_alias=AliasChoices('last_message_at', 'lastMessageAt'), serialization_alias='lastMessageAt', description="By the newest message, or the room's creation when it has none: DESC lists the rooms with recent activity first")
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)
RoomOrder = RoomOrderCreatedAt | RoomOrderTitle | RoomOrderLastMessageAt

class StructureInput(BaseModel):
    """A reference to an object held by another Arkitekt service"""
    identifier: str
    object: int
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ToolCallInput(BaseModel):
    """A tool call input"""
    id: str
    function: FunctionCallInput
    type: ToolType
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ToolInput(BaseModel):
    """A large language model function call"""
    type: Annotated[ToolType | None, GraphQLDefault('FUNCTION')] = None
    'Default: FUNCTION'
    function: FunctionDefinitionInput
    model_config = ConfigDict(frozen=True, extra='forbid', populate_by_name=True, use_enum_values=True)

class ChromaCollection(BaseModel):
    """A collection of documents searchable by string"""
    __identifier__: ClassVar[Literal['@alpaka/chromacollection']] = '@alpaka/chromacollection'
    typename: Literal['ChromaCollection'] = Field(alias='__typename', default='ChromaCollection', exclude=True)
    id: ID
    name: str
    'The human-readable name of the collection, unique within its organization'
    description: str
    created_at: datetime = Field(alias='createdAt')
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ChromaCollection"""
        document = 'fragment ChromaCollection on ChromaCollection {\n  id\n  name\n  description\n  createdAt\n  __typename\n}'
        name = 'ChromaCollection'
        type = 'ChromaCollection'

class Document(BaseModel):
    """A document stored in a collection"""
    typename: Literal['Document'] = Field(alias='__typename', default='Document', exclude=True)
    id: str
    content: str
    metadata: Any | None = Field(default=None)
    'The metadata stored alongside the document'
    distance: float | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Document"""
        document = 'fragment Document on Document {\n  id\n  content\n  metadata\n  distance\n  __typename\n}'
        name = 'Document'
        type = 'Document'

class LLMModelProvider(BaseModel):
    """A provider of LLMs"""
    __identifier__: ClassVar[Literal['@alpaka/provider']] = '@alpaka/provider'
    typename: Literal['Provider'] = Field(alias='__typename', default='Provider', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class LLMModelEmbedderFor(BaseModel):
    """A collection of documents searchable by string"""
    __identifier__: ClassVar[Literal['@alpaka/chromacollection']] = '@alpaka/chromacollection'
    typename: Literal['ChromaCollection'] = Field(alias='__typename', default='ChromaCollection', exclude=True)
    id: ID
    name: str
    'The human-readable name of the collection, unique within its organization'
    model_config = ConfigDict(frozen=True)

class LLMModel(BaseModel):
    """A LLM model to chage with"""
    __identifier__: ClassVar[Literal['@alpaka/llmmodel']] = '@alpaka/llmmodel'
    typename: Literal['LLMModel'] = Field(alias='__typename', default='LLMModel', exclude=True)
    id: ID
    provider: LLMModelProvider
    features: tuple[FeatureType, ...]
    'The features supported by the model'
    embedder_for: tuple[LLMModelEmbedderFor, ...] = Field(alias='embedderFor')
    'The collections that can be embedded with this model'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for LLMModel"""
        document = 'fragment LLMModel on LLMModel {\n  id\n  provider {\n    id\n    name\n    __typename\n  }\n  features\n  embedderFor {\n    id\n    name\n    __typename\n  }\n  __typename\n}'
        name = 'LLMModel'
        type = 'LLMModel'

class Memory(BaseModel):
    """Something an assistant remembers about the person who assigned its task"""
    typename: Literal['Memory'] = Field(alias='__typename', default='Memory', exclude=True)
    id: ID
    name: str
    'A short slug the memory is found and replaced by, unique per person'
    description: str
    'One line saying what the memory holds: what an assistant reads in the index'
    content: str
    'The memory itself'
    kind: MemoryKind
    'What the memory is about'
    updated_at: datetime = Field(alias='updatedAt')
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Memory"""
        document = 'fragment Memory on Memory {\n  id\n  name\n  description\n  content\n  kind\n  updatedAt\n  __typename\n}'
        name = 'Memory'
        type = 'Memory'

class MemoryIndexEntry(BaseModel):
    """Something an assistant remembers about the person who assigned its task"""
    typename: Literal['Memory'] = Field(alias='__typename', default='Memory', exclude=True)
    id: ID
    name: str
    'A short slug the memory is found and replaced by, unique per person'
    description: str
    'One line saying what the memory holds: what an assistant reads in the index'
    kind: MemoryKind
    'What the memory is about'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MemoryIndexEntry"""
        document = 'fragment MemoryIndexEntry on Memory {\n  id\n  name\n  description\n  kind\n  __typename\n}'
        name = 'MemoryIndexEntry'
        type = 'Memory'

class Instructions(BaseModel):
    """What a person wants every assistant that answers them to follow, in their own words"""
    typename: Literal['Instructions'] = Field(alias='__typename', default='Instructions', exclude=True)
    id: ID
    text: str
    'The instructions, as Markdown'
    updated_at: datetime = Field(alias='updatedAt')
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Instructions"""
        document = 'fragment Instructions on Instructions {\n  id\n  text\n  updatedAt\n  __typename\n}'
        name = 'Instructions'
        type = 'Instructions'

class ListMessageAgent(BaseModel):
    """A participant in a room"""
    typename: Literal['Agent'] = Field(alias='__typename', default='Agent', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ListMessageAttachedStructures(BaseModel):
    """A reference to an object held by another Arkitekt service"""
    typename: Literal['Structure'] = Field(alias='__typename', default='Structure', exclude=True)
    object: int
    identifier: str
    model_config = ConfigDict(frozen=True)

class ListMessage(BaseModel):
    """Message represent the message of an agent on a room"""
    __identifier__: ClassVar[Literal['@alpaka/message']] = '@alpaka/message'
    typename: Literal['Message'] = Field(alias='__typename', default='Message', exclude=True)
    id: ID
    text: str
    'A clear text representation of the rich comment'
    is_streaming: bool = Field(alias='isStreaming')
    'Whether this message is still being written'
    agent: ListMessageAgent
    'The user that created this comment'
    attached_structures: tuple[ListMessageAttachedStructures, ...] = Field(alias='attachedStructures')
    'The objects this message was posted about'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ListMessage"""
        document = 'fragment ListMessage on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}'
        name = 'ListMessage'
        type = 'Message'

class ProviderModels(BaseModel):
    """A LLM model to chage with"""
    __identifier__: ClassVar[Literal['@alpaka/llmmodel']] = '@alpaka/llmmodel'
    typename: Literal['LLMModel'] = Field(alias='__typename', default='LLMModel', exclude=True)
    id: ID
    model_id: str = Field(alias='modelId')
    features: tuple[FeatureType, ...]
    'The features supported by the model'
    model_config = ConfigDict(frozen=True)

class Provider(BaseModel):
    """A provider of LLMs"""
    __identifier__: ClassVar[Literal['@alpaka/provider']] = '@alpaka/provider'
    typename: Literal['Provider'] = Field(alias='__typename', default='Provider', exclude=True)
    id: ID
    name: str
    models: tuple[ProviderModels, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Provider"""
        document = 'fragment Provider on Provider {\n  id\n  name\n  models {\n    id\n    modelId\n    features\n    __typename\n  }\n  __typename\n}'
        name = 'Provider'
        type = 'Provider'

class ChatResponseUsage(BaseModel):
    """No documentation"""
    typename: Literal['Usage'] = Field(alias='__typename', default='Usage', exclude=True)
    prompt_tokens: int = Field(alias='promptTokens')
    completion_tokens: int = Field(alias='completionTokens')
    total_tokens: int = Field(alias='totalTokens')
    model_config = ConfigDict(frozen=True)

class ChatResponseChoicesThinkingBlocks(BaseModel):
    """No documentation"""
    typename: Literal['ThinkingBlock'] = Field(alias='__typename', default='ThinkingBlock', exclude=True)
    type: ThinkingBlockType
    thinking: str
    signature: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ChatResponseChoicesMessageFunctionCall(BaseModel):
    """The type of the tool"""
    typename: Literal['FunctionCall'] = Field(alias='__typename', default='FunctionCall', exclude=True)
    name: str
    arguments: str
    model_config = ConfigDict(frozen=True)

class ChatResponseChoicesMessageToolCallsFunction(BaseModel):
    """The type of the tool"""
    typename: Literal['FunctionCall'] = Field(alias='__typename', default='FunctionCall', exclude=True)
    name: str
    arguments: str
    model_config = ConfigDict(frozen=True)

class ChatResponseChoicesMessageToolCalls(BaseModel):
    """A function definition for a large language model"""
    typename: Literal['ToolCall'] = Field(alias='__typename', default='ToolCall', exclude=True)
    id: str
    type: ToolType
    function: ChatResponseChoicesMessageToolCallsFunction
    model_config = ConfigDict(frozen=True)

class ChatResponseChoicesMessage(BaseModel):
    """No documentation"""
    typename: Literal['ChatMessage'] = Field(alias='__typename', default='ChatMessage', exclude=True)
    role: Role
    content: str | None = Field(default=None)
    name: str | None = Field(default=None)
    tool_call_id: str | None = Field(default=None, alias='toolCallId')
    function_call: ChatResponseChoicesMessageFunctionCall | None = Field(default=None, alias='functionCall')
    tool_calls: tuple[ChatResponseChoicesMessageToolCalls, ...] | None = Field(default=None, alias='toolCalls')
    model_config = ConfigDict(frozen=True)

class ChatResponseChoices(BaseModel):
    """No documentation"""
    typename: Literal['Choice'] = Field(alias='__typename', default='Choice', exclude=True)
    index: int
    finish_reason: str | None = Field(default=None, alias='finishReason')
    reasoning_content: str | None = Field(default=None, alias='reasoningContent')
    thinking_blocks: tuple[ChatResponseChoicesThinkingBlocks, ...] | None = Field(default=None, alias='thinkingBlocks')
    message: ChatResponseChoicesMessage
    model_config = ConfigDict(frozen=True)

class ChatResponse(ChatResponseTraits, BaseModel):
    """No documentation"""
    typename: Literal['ChatResponse'] = Field(alias='__typename', default='ChatResponse', exclude=True)
    id: str
    object: str
    created: int
    model: str
    usage: ChatResponseUsage | None = Field(default=None)
    choices: tuple[ChatResponseChoices, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ChatResponse"""
        document = 'fragment ChatResponse on ChatResponse {\n  id\n  object\n  created\n  model\n  usage {\n    promptTokens\n    completionTokens\n    totalTokens\n    __typename\n  }\n  choices {\n    index\n    finishReason\n    reasoningContent\n    thinkingBlocks {\n      type\n      thinking\n      signature\n      __typename\n    }\n    message {\n      role\n      content\n      name\n      toolCallId\n      functionCall {\n        name\n        arguments\n        __typename\n      }\n      toolCalls {\n        id\n        type\n        function {\n          name\n          arguments\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'ChatResponse'
        type = 'ChatResponse'

class Room(BaseModel):
    """A room agents and users converse in"""
    __identifier__: ClassVar[Literal['@alpaka/room']] = '@alpaka/room'
    typename: Literal['Room'] = Field(alias='__typename', default='Room', exclude=True)
    id: ID
    title: str
    'The Title of the Room'
    description: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Room"""
        document = 'fragment Room on Room {\n  id\n  title\n  description\n  __typename\n}'
        name = 'Room'
        type = 'Room'

class MessageAgentRoom(BaseModel):
    """A room agents and users converse in"""
    __identifier__: ClassVar[Literal['@alpaka/room']] = '@alpaka/room'
    typename: Literal['Room'] = Field(alias='__typename', default='Room', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class MessageAgent(BaseModel):
    """A participant in a room"""
    typename: Literal['Agent'] = Field(alias='__typename', default='Agent', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    room: MessageAgentRoom
    'The room this agent participates in'
    model_config = ConfigDict(frozen=True)

class MessageRoom(BaseModel):
    """A room agents and users converse in"""
    __identifier__: ClassVar[Literal['@alpaka/room']] = '@alpaka/room'
    typename: Literal['Room'] = Field(alias='__typename', default='Room', exclude=True)
    id: ID
    title: str
    'The Title of the Room'
    model_config = ConfigDict(frozen=True)

class MessageAttachedStructures(BaseModel):
    """A reference to an object held by another Arkitekt service"""
    typename: Literal['Structure'] = Field(alias='__typename', default='Structure', exclude=True)
    object: int
    identifier: str
    model_config = ConfigDict(frozen=True)

class Message(BaseModel):
    """Message represent the message of an agent on a room"""
    __identifier__: ClassVar[Literal['@alpaka/message']] = '@alpaka/message'
    typename: Literal['Message'] = Field(alias='__typename', default='Message', exclude=True)
    id: ID
    text: str
    'A clear text representation of the rich comment'
    is_streaming: bool = Field(alias='isStreaming')
    'Whether this message is still being written'
    agent: MessageAgent
    'The user that created this comment'
    room: MessageRoom
    before: tuple[ListMessage, ...]
    attached_structures: tuple[MessageAttachedStructures, ...] = Field(alias='attachedStructures')
    'The objects this message was posted about'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Message"""
        document = 'fragment ListMessage on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nfragment Message on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    room {\n      id\n      __typename\n    }\n    __typename\n  }\n  room {\n    id\n    title\n    __typename\n  }\n  before {\n    ...ListMessage\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}'
        name = 'Message'
        type = 'Message'

class ChatMutation(BaseModel):
    """No documentation found for this operation."""
    chat: ChatResponse
    'Send a chat completion request'

    class Arguments(BaseModel):
        """Arguments for Chat """
        input: ChatInput

    class Meta:
        """Meta class for Chat """
        document = 'fragment ChatResponse on ChatResponse {\n  id\n  object\n  created\n  model\n  usage {\n    promptTokens\n    completionTokens\n    totalTokens\n    __typename\n  }\n  choices {\n    index\n    finishReason\n    reasoningContent\n    thinkingBlocks {\n      type\n      thinking\n      signature\n      __typename\n    }\n    message {\n      role\n      content\n      name\n      toolCallId\n      functionCall {\n        name\n        arguments\n        __typename\n      }\n      toolCalls {\n        id\n        type\n        function {\n          name\n          arguments\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation Chat($input: ChatInput!) {\n  chat(input: $input) {\n    ...ChatResponse\n    __typename\n  }\n}'

class CreateCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_collection: ChromaCollection = Field(alias='createCollection')
    'Create a searchable collection of documents'

    class Arguments(BaseModel):
        """Arguments for CreateCollection """
        input: ChromaCollectionInput

    class Meta:
        """Meta class for CreateCollection """
        document = 'fragment ChromaCollection on ChromaCollection {\n  id\n  name\n  description\n  createdAt\n  __typename\n}\n\nmutation CreateCollection($input: ChromaCollectionInput!) {\n  createCollection(input: $input) {\n    ...ChromaCollection\n    __typename\n  }\n}'

class EnsureCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    ensure_collection: ChromaCollection = Field(alias='ensureCollection')
    'Create a collection, or update it if it already exists'

    class Arguments(BaseModel):
        """Arguments for EnsureCollection """
        input: ChromaCollectionInput

    class Meta:
        """Meta class for EnsureCollection """
        document = 'fragment ChromaCollection on ChromaCollection {\n  id\n  name\n  description\n  createdAt\n  __typename\n}\n\nmutation EnsureCollection($input: ChromaCollectionInput!) {\n  ensureCollection(input: $input) {\n    ...ChromaCollection\n    __typename\n  }\n}'

class AddDocumentsToCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    add_documents_to_collection: tuple[Document, ...] = Field(alias='addDocumentsToCollection')
    'Embed documents and add them to a collection'

    class Arguments(BaseModel):
        """Arguments for AddDocumentsToCollection """
        input: AddDocumentsToCollectionInput

    class Meta:
        """Meta class for AddDocumentsToCollection """
        document = 'fragment Document on Document {\n  id\n  content\n  metadata\n  distance\n  __typename\n}\n\nmutation AddDocumentsToCollection($input: AddDocumentsToCollectionInput!) {\n  addDocumentsToCollection(input: $input) {\n    ...Document\n    __typename\n  }\n}'

class GenerateImageMutationGenerateImage(BaseModel):
    """A generated image, base64 encoded"""
    typename: Literal['ImageResponse'] = Field(alias='__typename', default='ImageResponse', exclude=True)
    image: str
    model_config = ConfigDict(frozen=True)

class GenerateImageMutation(BaseModel):
    """No documentation found for this operation."""
    generate_image: GenerateImageMutationGenerateImage = Field(alias='generateImage')
    'Generate an image from a text description'

    class Arguments(BaseModel):
        """Arguments for GenerateImage """
        input: ImageInput

    class Meta:
        """Meta class for GenerateImage """
        document = 'mutation GenerateImage($input: ImageInput!) {\n  generateImage(input: $input) {\n    image\n    __typename\n  }\n}'

class RememberMutation(BaseModel):
    """No documentation found for this operation."""
    remember: Memory
    "Remember something about the person who assigned the task, replacing the memory of that name. Needs the task's provenance token"

    class Arguments(BaseModel):
        """Arguments for Remember """
        input: MemoryInput

    class Meta:
        """Meta class for Remember """
        document = 'fragment Memory on Memory {\n  id\n  name\n  description\n  content\n  kind\n  updatedAt\n  __typename\n}\n\nmutation Remember($input: MemoryInput!) {\n  remember(input: $input) {\n    ...Memory\n    __typename\n  }\n}'

class ForgetMutation(BaseModel):
    """No documentation found for this operation."""
    forget: bool
    "Forget one of the assigner's memories by name; whether there was one"

    class Arguments(BaseModel):
        """Arguments for Forget """
        name: str

    class Meta:
        """Meta class for Forget """
        document = 'mutation Forget($name: String!) {\n  forget(input: {name: $name})\n}'

class SetMyInstructionsMutation(BaseModel):
    """No documentation found for this operation."""
    set_my_instructions: Instructions = Field(alias='setMyInstructions')
    'Replace your own standing instructions, which every assistant that answers you reads. Refused in a task'

    class Arguments(BaseModel):
        """Arguments for SetMyInstructions """
        input: InstructionsInput

    class Meta:
        """Meta class for SetMyInstructions """
        document = 'fragment Instructions on Instructions {\n  id\n  text\n  updatedAt\n  __typename\n}\n\nmutation SetMyInstructions($input: InstructionsInput!) {\n  setMyInstructions(input: $input) {\n    ...Instructions\n    __typename\n  }\n}'

class SendMutation(BaseModel):
    """No documentation found for this operation."""
    send: Message
    'Post a complete message into a room'

    class Arguments(BaseModel):
        """Arguments for Send """
        text: str
        room: ID
        agent_id: str = Field(validation_alias=AliasChoices('agent_id', 'agentId'), serialization_alias='agentId')
        attach_structures: list[StructureInput] | None = Field(validation_alias=AliasChoices('attach_structures', 'attachStructures'), serialization_alias='attachStructures', default=None)

    class Meta:
        """Meta class for Send """
        document = 'fragment ListMessage on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nfragment Message on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    room {\n      id\n      __typename\n    }\n    __typename\n  }\n  room {\n    id\n    title\n    __typename\n  }\n  before {\n    ...ListMessage\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nmutation Send($text: String!, $room: ID!, $agentId: String!, $attachStructures: [StructureInput!]) {\n  send(\n    input: {text: $text, room: $room, agentId: $agentId, attachStructures: $attachStructures}\n  ) {\n    ...Message\n    __typename\n  }\n}'

class CreateProviderMutation(BaseModel):
    """No documentation found for this operation."""
    create_provider: Provider = Field(alias='createProvider')
    'Configure a new LLM provider and list the models it offers'

    class Arguments(BaseModel):
        """Arguments for CreateProvider """
        input: ProviderInput

    class Meta:
        """Meta class for CreateProvider """
        document = 'fragment Provider on Provider {\n  id\n  name\n  models {\n    id\n    modelId\n    features\n    __typename\n  }\n  __typename\n}\n\nmutation CreateProvider($input: ProviderInput!) {\n  createProvider(input: $input) {\n    ...Provider\n    __typename\n  }\n}'

class PullMutationPull(BaseModel):
    """The outcome of pulling a model"""
    typename: Literal['OllamaPullResult'] = Field(alias='__typename', default='OllamaPullResult', exclude=True)
    status: str
    detail: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class PullMutation(BaseModel):
    """No documentation found for this operation."""
    pull: PullMutationPull
    'Pull a model into an Ollama provider, or a decision model into an Ollaya provider'

    class Arguments(BaseModel):
        """Arguments for Pull """
        input: PullInput

    class Meta:
        """Meta class for Pull """
        document = 'mutation Pull($input: PullInput!) {\n  pull(input: $input) {\n    status\n    detail\n    __typename\n  }\n}'

class CreateRoomMutation(BaseModel):
    """No documentation found for this operation."""
    create_room: Room = Field(alias='createRoom')
    'Open a new room'

    class Arguments(BaseModel):
        """Arguments for CreateRoom """
        title: str | None = Field(default=None)
        description: str | None = Field(default=None)

    class Meta:
        """Meta class for CreateRoom """
        document = 'fragment Room on Room {\n  id\n  title\n  description\n  __typename\n}\n\nmutation CreateRoom($title: String, $description: String) {\n  createRoom(input: {title: $title, description: $description}) {\n    ...Room\n    __typename\n  }\n}'

class StartMessageMutation(BaseModel):
    """No documentation found for this operation."""
    start_message: ListMessage = Field(alias='startMessage')
    'Open a message to stream text into. Only the starting agent (same user and client) can append to or finish it.'

    class Arguments(BaseModel):
        """Arguments for StartMessage """
        room: ID
        agent_id: str = Field(validation_alias=AliasChoices('agent_id', 'agentId'), serialization_alias='agentId')
        parent: ID | None = Field(default=None)
        text: str | None = Field(default=None)

    class Meta:
        """Meta class for StartMessage """
        document = 'fragment ListMessage on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nmutation StartMessage($room: ID!, $agentId: String!, $parent: ID, $text: String) {\n  startMessage(\n    input: {room: $room, agentId: $agentId, parent: $parent, text: $text}\n  ) {\n    ...ListMessage\n    __typename\n  }\n}'

class AppendMessageMutation(BaseModel):
    """No documentation found for this operation."""
    append_message: ListMessage = Field(alias='appendMessage')
    'Append a delta to a streaming message. Batch deltas (every ~100-250 ms or ~30 characters) and await each call before sending the next, so they arrive in order.'

    class Arguments(BaseModel):
        """Arguments for AppendMessage """
        message: ID
        delta: str

    class Meta:
        """Meta class for AppendMessage """
        document = 'fragment ListMessage on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nmutation AppendMessage($message: ID!, $delta: String!) {\n  appendMessage(input: {message: $message, delta: $delta}) {\n    ...ListMessage\n    __typename\n  }\n}'

class FinishMessageMutation(BaseModel):
    """No documentation found for this operation."""
    finish_message: ListMessage = Field(alias='finishMessage')
    'Close a streaming message. Pass the full final text so any delta lost on the way is repaired; call it in a finally block so a crashed stream never stays open.'

    class Arguments(BaseModel):
        """Arguments for FinishMessage """
        message: ID
        text: str | None = Field(default=None)
        attach_structures: list[StructureInput] | None = Field(validation_alias=AliasChoices('attach_structures', 'attachStructures'), serialization_alias='attachStructures', default=None)

    class Meta:
        """Meta class for FinishMessage """
        document = 'fragment ListMessage on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nmutation FinishMessage($message: ID!, $text: String, $attachStructures: [StructureInput!]) {\n  finishMessage(\n    input: {message: $message, text: $text, attachStructures: $attachStructures}\n  ) {\n    ...ListMessage\n    __typename\n  }\n}'

class GetChromaCollectionQuery(BaseModel):
    """No documentation found for this operation."""
    chroma_collection: ChromaCollection = Field(alias='chromaCollection')
    'Get a single Chroma collection by ID'

    class Arguments(BaseModel):
        """Arguments for GetChromaCollection """
        id: ID

    class Meta:
        """Meta class for GetChromaCollection """
        document = 'fragment ChromaCollection on ChromaCollection {\n  id\n  name\n  description\n  createdAt\n  __typename\n}\n\nquery GetChromaCollection($id: ID!) {\n  chromaCollection(id: $id) {\n    ...ChromaCollection\n    __typename\n  }\n}'

class SearchChromaCollectionQueryOptions(BaseModel):
    """A collection of documents searchable by string"""
    __identifier__: ClassVar[Literal['@alpaka/chromacollection']] = '@alpaka/chromacollection'
    typename: Literal['ChromaCollection'] = Field(alias='__typename', default='ChromaCollection', exclude=True)
    value: ID
    label: str
    'The human-readable name of the collection, unique within its organization'
    model_config = ConfigDict(frozen=True)

class SearchChromaCollectionQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchChromaCollectionQueryOptions, ...]
    "List this organization's Chroma collections"

    class Arguments(BaseModel):
        """Arguments for SearchChromaCollection """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('10')] = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchChromaCollection """
        document = 'query SearchChromaCollection($search: String, $values: [ID!], $limit: Int = 10, $offset: Int = 0) {\n  options: chromaCollections(\n    filters: {search: $search, ids: $values}\n    pagination: {limit: $limit, offset: $offset}\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class ListChromaCollectionsQuery(BaseModel):
    """No documentation found for this operation."""
    chroma_collections: tuple[ChromaCollection, ...] = Field(alias='chromaCollections')
    "List this organization's Chroma collections"

    class Arguments(BaseModel):
        """Arguments for ListChromaCollections """
        filter: ChromaCollectionFilter | None = Field(default=None)
        order: list[ChromaCollectionOrder] | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListChromaCollections """
        document = 'fragment ChromaCollection on ChromaCollection {\n  id\n  name\n  description\n  createdAt\n  __typename\n}\n\nquery ListChromaCollections($filter: ChromaCollectionFilter, $order: [ChromaCollectionOrder!], $pagination: OffsetPaginationInput) {\n  chromaCollections(filters: $filter, ordering: $order, pagination: $pagination) {\n    ...ChromaCollection\n    __typename\n  }\n}'

class QueryDocumentsQuery(BaseModel):
    """No documentation found for this operation."""
    documents: tuple[Document, ...]
    'Search a collection for the documents most similar to some text'

    class Arguments(BaseModel):
        """Arguments for QueryDocuments """
        input: QueryInput

    class Meta:
        """Meta class for QueryDocuments """
        document = 'fragment Document on Document {\n  id\n  content\n  metadata\n  distance\n  __typename\n}\n\nquery QueryDocuments($input: QueryInput!) {\n  documents(input: $input) {\n    ...Document\n    __typename\n  }\n}'

class GetLLMModelQuery(BaseModel):
    """No documentation found for this operation."""
    llm_model: LLMModel = Field(alias='llmModel')
    'Get a single LLM model by ID'

    class Arguments(BaseModel):
        """Arguments for GetLLMModel """
        id: ID

    class Meta:
        """Meta class for GetLLMModel """
        document = 'fragment LLMModel on LLMModel {\n  id\n  provider {\n    id\n    name\n    __typename\n  }\n  features\n  embedderFor {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nquery GetLLMModel($id: ID!) {\n  llmModel(id: $id) {\n    ...LLMModel\n    __typename\n  }\n}'

class SearchLLMModelsQueryOptions(BaseModel):
    """A LLM model to chage with"""
    __identifier__: ClassVar[Literal['@alpaka/llmmodel']] = '@alpaka/llmmodel'
    typename: Literal['LLMModel'] = Field(alias='__typename', default='LLMModel', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchLLMModelsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchLLMModelsQueryOptions, ...]
    "List the LLM models reachable through this organization's providers"

    class Arguments(BaseModel):
        """Arguments for SearchLLMModels """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('10')] = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchLLMModels """
        document = 'query SearchLLMModels($search: String, $values: [ID!], $limit: Int = 10, $offset: Int = 0) {\n  options: llmModels(\n    filters: {search: $search, ids: $values}\n    pagination: {limit: $limit, offset: $offset}\n  ) {\n    value: id\n    label: modelId\n    __typename\n  }\n}'

class ListLLModelsQuery(BaseModel):
    """No documentation found for this operation."""
    llm_models: tuple[LLMModel, ...] = Field(alias='llmModels')
    "List the LLM models reachable through this organization's providers"

    class Arguments(BaseModel):
        """Arguments for ListLLModels """
        filter: LLMModelFilter | None = Field(default=None)
        order: list[LLMModelOrder] | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListLLModels """
        document = 'fragment LLMModel on LLMModel {\n  id\n  provider {\n    id\n    name\n    __typename\n  }\n  features\n  embedderFor {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nquery ListLLModels($filter: LLMModelFilter, $order: [LLMModelOrder!], $pagination: OffsetPaginationInput) {\n  llmModels(filters: $filter, ordering: $order, pagination: $pagination) {\n    ...LLMModel\n    __typename\n  }\n}'

class MemoryIndexQuery(BaseModel):
    """No documentation found for this operation."""
    memories: tuple[MemoryIndexEntry, ...]
    "What is remembered about the person who assigned the task this request is made for. Needs the task's provenance token"

    class Arguments(BaseModel):
        """Arguments for MemoryIndex """
        limit: Annotated[int | None, GraphQLDefault('200')] = Field(default=None)

    class Meta:
        """Meta class for MemoryIndex """
        document = 'fragment MemoryIndexEntry on Memory {\n  id\n  name\n  description\n  kind\n  __typename\n}\n\nquery MemoryIndex($limit: Int = 200) {\n  memories(pagination: {limit: $limit}, ordering: [{updatedAt: DESC}]) {\n    ...MemoryIndexEntry\n    __typename\n  }\n}'

class RecallQuery(BaseModel):
    """No documentation found for this operation."""
    memories: tuple[Memory, ...]
    "What is remembered about the person who assigned the task this request is made for. Needs the task's provenance token"

    class Arguments(BaseModel):
        """Arguments for Recall """
        search: str | None = Field(default=None)
        names: list[str] | None = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('5')] = Field(default=None)

    class Meta:
        """Meta class for Recall """
        document = 'fragment Memory on Memory {\n  id\n  name\n  description\n  content\n  kind\n  updatedAt\n  __typename\n}\n\nquery Recall($search: String, $names: [String!], $limit: Int = 5) {\n  memories(filters: {search: $search, names: $names}, pagination: {limit: $limit}) {\n    ...Memory\n    __typename\n  }\n}'

class GetMemoryQuery(BaseModel):
    """No documentation found for this operation."""
    memory: Memory
    "Get one of the assigner's memories by ID"

    class Arguments(BaseModel):
        """Arguments for GetMemory """
        id: ID

    class Meta:
        """Meta class for GetMemory """
        document = 'fragment Memory on Memory {\n  id\n  name\n  description\n  content\n  kind\n  updatedAt\n  __typename\n}\n\nquery GetMemory($id: ID!) {\n  memory(id: $id) {\n    ...Memory\n    __typename\n  }\n}'

class AssignerQueryAssigner(BaseModel):
    """A reflection on the real User"""
    typename: Literal['User'] = Field(alias='__typename', default='User', exclude=True)
    sub: str
    preferred_username: str = Field(alias='preferredUsername')
    name: str | None = Field(default=None)
    'The full name, if the issuer sends one.'
    model_config = ConfigDict(frozen=True)

class AssignerQuery(BaseModel):
    """No documentation found for this operation."""
    assigner: AssignerQueryAssigner
    'Who assigned the task this request is made for: whose memories it reaches'

    class Arguments(BaseModel):
        """Arguments for Assigner """
        pass

    class Meta:
        """Meta class for Assigner """
        document = 'query Assigner {\n  assigner {\n    sub\n    preferredUsername\n    name\n    __typename\n  }\n}'

class InstructionsQuery(BaseModel):
    """No documentation found for this operation."""
    instructions: Instructions | None = Field(default=None)
    "The standing instructions of the person who assigned the task this request is made for, if they wrote any. Needs the task's provenance token"

    class Arguments(BaseModel):
        """Arguments for Instructions """
        pass

    class Meta:
        """Meta class for Instructions """
        document = 'fragment Instructions on Instructions {\n  id\n  text\n  updatedAt\n  __typename\n}\n\nquery Instructions {\n  instructions {\n    ...Instructions\n    __typename\n  }\n}'

class MyInstructionsQuery(BaseModel):
    """No documentation found for this operation."""
    my_instructions: Instructions | None = Field(default=None, alias='myInstructions')
    'Your own standing instructions, if you wrote any. Refused in a task'

    class Arguments(BaseModel):
        """Arguments for MyInstructions """
        pass

    class Meta:
        """Meta class for MyInstructions """
        document = 'fragment Instructions on Instructions {\n  id\n  text\n  updatedAt\n  __typename\n}\n\nquery MyInstructions {\n  myInstructions {\n    ...Instructions\n    __typename\n  }\n}'

class GetMessageQuery(BaseModel):
    """No documentation found for this operation."""
    message: Message
    'Get a single message by ID'

    class Arguments(BaseModel):
        """Arguments for GetMessage """
        id: ID

    class Meta:
        """Meta class for GetMessage """
        document = 'fragment ListMessage on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nfragment Message on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    room {\n      id\n      __typename\n    }\n    __typename\n  }\n  room {\n    id\n    title\n    __typename\n  }\n  before {\n    ...ListMessage\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nquery GetMessage($id: ID!) {\n  message(id: $id) {\n    ...Message\n    __typename\n  }\n}'

class SearchMessagesQueryOptions(BaseModel):
    """Message represent the message of an agent on a room"""
    __identifier__: ClassVar[Literal['@alpaka/message']] = '@alpaka/message'
    typename: Literal['Message'] = Field(alias='__typename', default='Message', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchMessagesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchMessagesQueryOptions, ...]
    "List the messages in this organization's rooms"

    class Arguments(BaseModel):
        """Arguments for SearchMessages """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('10')] = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchMessages """
        document = 'query SearchMessages($search: String, $values: [ID!], $limit: Int = 10, $offset: Int = 0) {\n  options: messages(\n    filters: {search: $search, ids: $values}\n    pagination: {limit: $limit, offset: $offset}\n  ) {\n    value: id\n    label: title\n    __typename\n  }\n}'

class ListMessagesQuery(BaseModel):
    """No documentation found for this operation."""
    messages: tuple[ListMessage, ...]
    "List the messages in this organization's rooms"

    class Arguments(BaseModel):
        """Arguments for ListMessages """
        filter: MessageFilter | None = Field(default=None)
        order: list[MessageOrder] | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListMessages """
        document = 'fragment ListMessage on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nquery ListMessages($filter: MessageFilter, $order: [MessageOrder!], $pagination: OffsetPaginationInput) {\n  messages(filters: $filter, ordering: $order, pagination: $pagination) {\n    ...ListMessage\n    __typename\n  }\n}'

class GetRoomQuery(BaseModel):
    """No documentation found for this operation."""
    room: Room
    'Get a single room by ID'

    class Arguments(BaseModel):
        """Arguments for GetRoom """
        id: ID

    class Meta:
        """Meta class for GetRoom """
        document = 'fragment Room on Room {\n  id\n  title\n  description\n  __typename\n}\n\nquery GetRoom($id: ID!) {\n  room(id: $id) {\n    ...Room\n    __typename\n  }\n}'

class SearchRoomsQueryOptions(BaseModel):
    """A room agents and users converse in"""
    __identifier__: ClassVar[Literal['@alpaka/room']] = '@alpaka/room'
    typename: Literal['Room'] = Field(alias='__typename', default='Room', exclude=True)
    value: ID
    label: str
    'The Title of the Room'
    description: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class SearchRoomsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchRoomsQueryOptions, ...]
    'List the rooms in this organization'

    class Arguments(BaseModel):
        """Arguments for SearchRooms """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('10')] = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchRooms """
        document = 'query SearchRooms($search: String, $values: [ID!], $limit: Int = 10, $offset: Int = 0) {\n  options: rooms(\n    filters: {search: $search, ids: $values}\n    pagination: {limit: $limit, offset: $offset}\n  ) {\n    value: id\n    label: title\n    description: description\n    __typename\n  }\n}'

class ListRoomsQuery(BaseModel):
    """No documentation found for this operation."""
    rooms: tuple[Room, ...]
    'List the rooms in this organization'

    class Arguments(BaseModel):
        """Arguments for ListRooms """
        filter: RoomFilter | None = Field(default=None)
        order: list[RoomOrder] | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListRooms """
        document = 'fragment Room on Room {\n  id\n  title\n  description\n  __typename\n}\n\nquery ListRooms($filter: RoomFilter, $order: [RoomOrder!], $pagination: OffsetPaginationInput) {\n  rooms(filters: $filter, ordering: $order, pagination: $pagination) {\n    ...Room\n    __typename\n  }\n}'

class RoomMessagesQueryRoom(BaseModel):
    """A room agents and users converse in"""
    __identifier__: ClassVar[Literal['@alpaka/room']] = '@alpaka/room'
    typename: Literal['Room'] = Field(alias='__typename', default='Room', exclude=True)
    id: ID
    messages: tuple[ListMessage, ...]
    model_config = ConfigDict(frozen=True)

class RoomMessagesQuery(BaseModel):
    """No documentation found for this operation."""
    room: RoomMessagesQueryRoom
    'Get a single room by ID'

    class Arguments(BaseModel):
        """Arguments for RoomMessages """
        id: ID
        limit: Annotated[int | None, GraphQLDefault('50')] = Field(default=None)

    class Meta:
        """Meta class for RoomMessages """
        document = 'fragment ListMessage on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nquery RoomMessages($id: ID!, $limit: Int = 50) {\n  room(id: $id) {\n    id\n    messages(ordering: [{createdAt: DESC}], pagination: {limit: $limit}) {\n      ...ListMessage\n      __typename\n    }\n    __typename\n  }\n}'

class WatchRoomSubscriptionRoomJoin(BaseModel):
    """A participant in a room"""
    typename: Literal['Agent'] = Field(alias='__typename', default='Agent', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class WatchRoomSubscriptionRoomLeave(BaseModel):
    """A participant in a room"""
    typename: Literal['Agent'] = Field(alias='__typename', default='Agent', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class WatchRoomSubscriptionRoom(BaseModel):
    """Something that happened in a room"""
    typename: Literal['RoomEvent'] = Field(alias='__typename', default='RoomEvent', exclude=True)
    kind: RoomEventKind
    message: ListMessage | None = Field(default=None)
    'The message, for MESSAGE_* events'
    join: WatchRoomSubscriptionRoomJoin | None = Field(default=None)
    'The agent that joined, for JOIN events'
    leave: WatchRoomSubscriptionRoomLeave | None = Field(default=None)
    'The agent that left, for LEAVE events'
    model_config = ConfigDict(frozen=True)

class WatchRoomSubscription(BaseModel):
    """No documentation found for this operation."""
    room: WatchRoomSubscriptionRoom
    'Join a room and receive its events: messages created, streamed into and finished, and agents joining or leaving'

    class Arguments(BaseModel):
        """Arguments for WatchRoom """
        room: ID
        agent_id: ID = Field(validation_alias=AliasChoices('agent_id', 'agentId'), serialization_alias='agentId')
        filter_own: bool | None = Field(validation_alias=AliasChoices('filter_own', 'filterOwn'), serialization_alias='filterOwn', default=None)

    class Meta:
        """Meta class for WatchRoom """
        document = 'fragment ListMessage on Message {\n  id\n  text\n  isStreaming\n  agent {\n    id\n    name\n    __typename\n  }\n  attachedStructures {\n    object\n    identifier\n    __typename\n  }\n  __typename\n}\n\nsubscription WatchRoom($room: ID!, $agentId: ID!, $filterOwn: Boolean) {\n  room(room: $room, agentId: $agentId, filterOwn: $filterOwn) {\n    kind\n    message {\n      ...ListMessage\n      __typename\n    }\n    join {\n      id\n      name\n      __typename\n    }\n    leave {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n}'

class AlpakaApi:
    """Every operation of this API as a method. Generated by turms.

Each method hands its operation to ``execute``, ``aexecute``, ``subscribe``, ``asubscribe`` of ``self``, which the class this one is mixed into (or a base of it) provides."""
    __scopes__: ClassVar[tuple[str, ...]] = ('alpaka_chat', 'alpaka_providers', 'alpaka_read', 'alpaka_write')

    async def achat(self, messages: Iterable[ChatMessageInput], model: IDCoercible | None | UnsetType=UNSET, tools: Iterable[ToolInput] | None | UnsetType=UNSET, tool_choice: Any | None | UnsetType=UNSET, temperature: float | None | UnsetType=UNSET, max_tokens: int | None | UnsetType=UNSET, top_p: float | None | UnsetType=UNSET, frequency_penalty: float | None | UnsetType=UNSET, presence_penalty: float | None | UnsetType=UNSET, stop: Iterable[str] | None | UnsetType=UNSET, n: int | None | UnsetType=UNSET, response_format: Any | None | UnsetType=UNSET, task: TaskLike | None=None) -> ChatResponse:
        """Chat 

Send a chat completion request

Args:
    messages: A chat message input (required) (list) (required)
    model: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID.
    tools: A large language model function call (required) (list)
    tool_choice: The `JSON` scalar type represents JSON values as specified by [ECMA-404](https://ecma-international.org/wp-content/uploads/ECMA-404_2nd_edition_december_2017.pdf).
    temperature: The `Float` scalar type represents signed double-precision fractional values as specified by [IEEE 754](https://en.wikipedia.org/wiki/IEEE_floating_point).
    max_tokens: The `Int` scalar type represents non-fractional signed whole numeric values. Int can represent values between -(2^31) and 2^31 - 1.
    top_p: The `Float` scalar type represents signed double-precision fractional values as specified by [IEEE 754](https://en.wikipedia.org/wiki/IEEE_floating_point).
    frequency_penalty: The `Float` scalar type represents signed double-precision fractional values as specified by [IEEE 754](https://en.wikipedia.org/wiki/IEEE_floating_point).
    presence_penalty: The `Float` scalar type represents signed double-precision fractional values as specified by [IEEE 754](https://en.wikipedia.org/wiki/IEEE_floating_point).
    stop: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text. (required) (list)
    n: The `Int` scalar type represents non-fractional signed whole numeric values. Int can represent values between -(2^31) and 2^31 - 1.
    response_format: The `JSON` scalar type represents JSON values as specified by [ECMA-404](https://ecma-international.org/wp-content/uploads/ECMA-404_2nd_edition_december_2017.pdf).
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ChatResponse
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['messages'] = messages
        if model is not UNSET:
            _input['model'] = model
        if tools is not UNSET:
            _input['tools'] = tools
        if tool_choice is not UNSET:
            _input['toolChoice'] = tool_choice
        if temperature is not UNSET:
            _input['temperature'] = temperature
        if max_tokens is not UNSET:
            _input['maxTokens'] = max_tokens
        if top_p is not UNSET:
            _input['topP'] = top_p
        if frequency_penalty is not UNSET:
            _input['frequencyPenalty'] = frequency_penalty
        if presence_penalty is not UNSET:
            _input['presencePenalty'] = presence_penalty
        if stop is not UNSET:
            _input['stop'] = stop
        if n is not UNSET:
            _input['n'] = n
        if response_format is not UNSET:
            _input['responseFormat'] = response_format
        variables['input'] = _input
        return (await self.aexecute(ChatMutation, variables, task=task)).chat

    def chat(self, messages: Iterable[ChatMessageInput], model: IDCoercible | None | UnsetType=UNSET, tools: Iterable[ToolInput] | None | UnsetType=UNSET, tool_choice: Any | None | UnsetType=UNSET, temperature: float | None | UnsetType=UNSET, max_tokens: int | None | UnsetType=UNSET, top_p: float | None | UnsetType=UNSET, frequency_penalty: float | None | UnsetType=UNSET, presence_penalty: float | None | UnsetType=UNSET, stop: Iterable[str] | None | UnsetType=UNSET, n: int | None | UnsetType=UNSET, response_format: Any | None | UnsetType=UNSET, task: TaskLike | None=None) -> ChatResponse:
        """Chat 

Send a chat completion request

Args:
    messages: A chat message input (required) (list) (required)
    model: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID.
    tools: A large language model function call (required) (list)
    tool_choice: The `JSON` scalar type represents JSON values as specified by [ECMA-404](https://ecma-international.org/wp-content/uploads/ECMA-404_2nd_edition_december_2017.pdf).
    temperature: The `Float` scalar type represents signed double-precision fractional values as specified by [IEEE 754](https://en.wikipedia.org/wiki/IEEE_floating_point).
    max_tokens: The `Int` scalar type represents non-fractional signed whole numeric values. Int can represent values between -(2^31) and 2^31 - 1.
    top_p: The `Float` scalar type represents signed double-precision fractional values as specified by [IEEE 754](https://en.wikipedia.org/wiki/IEEE_floating_point).
    frequency_penalty: The `Float` scalar type represents signed double-precision fractional values as specified by [IEEE 754](https://en.wikipedia.org/wiki/IEEE_floating_point).
    presence_penalty: The `Float` scalar type represents signed double-precision fractional values as specified by [IEEE 754](https://en.wikipedia.org/wiki/IEEE_floating_point).
    stop: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text. (required) (list)
    n: The `Int` scalar type represents non-fractional signed whole numeric values. Int can represent values between -(2^31) and 2^31 - 1.
    response_format: The `JSON` scalar type represents JSON values as specified by [ECMA-404](https://ecma-international.org/wp-content/uploads/ECMA-404_2nd_edition_december_2017.pdf).
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ChatResponse
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['messages'] = messages
        if model is not UNSET:
            _input['model'] = model
        if tools is not UNSET:
            _input['tools'] = tools
        if tool_choice is not UNSET:
            _input['toolChoice'] = tool_choice
        if temperature is not UNSET:
            _input['temperature'] = temperature
        if max_tokens is not UNSET:
            _input['maxTokens'] = max_tokens
        if top_p is not UNSET:
            _input['topP'] = top_p
        if frequency_penalty is not UNSET:
            _input['frequencyPenalty'] = frequency_penalty
        if presence_penalty is not UNSET:
            _input['presencePenalty'] = presence_penalty
        if stop is not UNSET:
            _input['stop'] = stop
        if n is not UNSET:
            _input['n'] = n
        if response_format is not UNSET:
            _input['responseFormat'] = response_format
        variables['input'] = _input
        return self.execute(ChatMutation, variables, task=task).chat

    async def acreate_collection(self, name: str, embedder: IDCoercible, description: str | None | UnsetType=UNSET, task: TaskLike | None=None) -> ChromaCollection:
        """CreateCollection 

Create a searchable collection of documents

Args:
    name: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text. (required)
    embedder: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID. (required)
    description: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ChromaCollection
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['name'] = name
        _input['embedder'] = embedder
        if description is not UNSET:
            _input['description'] = description
        variables['input'] = _input
        return (await self.aexecute(CreateCollectionMutation, variables, task=task)).create_collection

    def create_collection(self, name: str, embedder: IDCoercible, description: str | None | UnsetType=UNSET, task: TaskLike | None=None) -> ChromaCollection:
        """CreateCollection 

Create a searchable collection of documents

Args:
    name: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text. (required)
    embedder: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID. (required)
    description: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ChromaCollection
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['name'] = name
        _input['embedder'] = embedder
        if description is not UNSET:
            _input['description'] = description
        variables['input'] = _input
        return self.execute(CreateCollectionMutation, variables, task=task).create_collection

    async def aensure_collection(self, name: str, embedder: IDCoercible, description: str | None | UnsetType=UNSET, task: TaskLike | None=None) -> ChromaCollection:
        """EnsureCollection 

Create a collection, or update it if it already exists

Args:
    name: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text. (required)
    embedder: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID. (required)
    description: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ChromaCollection
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['name'] = name
        _input['embedder'] = embedder
        if description is not UNSET:
            _input['description'] = description
        variables['input'] = _input
        return (await self.aexecute(EnsureCollectionMutation, variables, task=task)).ensure_collection

    def ensure_collection(self, name: str, embedder: IDCoercible, description: str | None | UnsetType=UNSET, task: TaskLike | None=None) -> ChromaCollection:
        """EnsureCollection 

Create a collection, or update it if it already exists

Args:
    name: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text. (required)
    embedder: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID. (required)
    description: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ChromaCollection
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['name'] = name
        _input['embedder'] = embedder
        if description is not UNSET:
            _input['description'] = description
        variables['input'] = _input
        return self.execute(EnsureCollectionMutation, variables, task=task).ensure_collection

    async def aadd_documents_to_collection(self, collection: IDCoercible, documents: Iterable[DocumentInput], task: TaskLike | None=None) -> tuple[Document, ...]:
        """AddDocumentsToCollection 

Embed documents and add them to a collection

Args:
    collection: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID. (required)
    documents: A document to put into the vector database (required) (list) (required)
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[Document]
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['collection'] = collection
        _input['documents'] = documents
        variables['input'] = _input
        return (await self.aexecute(AddDocumentsToCollectionMutation, variables, task=task)).add_documents_to_collection

    def add_documents_to_collection(self, collection: IDCoercible, documents: Iterable[DocumentInput], task: TaskLike | None=None) -> tuple[Document, ...]:
        """AddDocumentsToCollection 

Embed documents and add them to a collection

Args:
    collection: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID. (required)
    documents: A document to put into the vector database (required) (list) (required)
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[Document]
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['collection'] = collection
        _input['documents'] = documents
        variables['input'] = _input
        return self.execute(AddDocumentsToCollectionMutation, variables, task=task).add_documents_to_collection

    async def agenerate_image(self, description: str, model: IDCoercible | None | UnsetType=UNSET, task: TaskLike | None=None) -> GenerateImageMutationGenerateImage:
        """GenerateImage 

Generate an image from a text description

Args:
    model: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID.
    description: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text. (required)
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    GenerateImageMutationGenerateImage
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        if model is not UNSET:
            _input['model'] = model
        _input['description'] = description
        variables['input'] = _input
        return (await self.aexecute(GenerateImageMutation, variables, task=task)).generate_image

    def generate_image(self, description: str, model: IDCoercible | None | UnsetType=UNSET, task: TaskLike | None=None) -> GenerateImageMutationGenerateImage:
        """GenerateImage 

Generate an image from a text description

Args:
    model: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID.
    description: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text. (required)
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    GenerateImageMutationGenerateImage
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        if model is not UNSET:
            _input['model'] = model
        _input['description'] = description
        variables['input'] = _input
        return self.execute(GenerateImageMutation, variables, task=task).generate_image

    async def aremember(self, name: str, description: str, content: str, kind: MemoryKind, task: TaskLike | None=None) -> Memory:
        """Remember 

Remember something about the person who assigned the task, replacing the memory of that name. Needs the task's provenance token

Args:
    name: A short slug to find and replace the memory by: `prefers-tiff-exports`
    description: One line saying what the memory holds, read in the index every turn
    content: The memory itself
    kind: What the memory is about
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Memory
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['name'] = name
        _input['description'] = description
        _input['content'] = content
        _input['kind'] = kind
        variables['input'] = _input
        return (await self.aexecute(RememberMutation, variables, task=task)).remember

    def remember(self, name: str, description: str, content: str, kind: MemoryKind, task: TaskLike | None=None) -> Memory:
        """Remember 

Remember something about the person who assigned the task, replacing the memory of that name. Needs the task's provenance token

Args:
    name: A short slug to find and replace the memory by: `prefers-tiff-exports`
    description: One line saying what the memory holds, read in the index every turn
    content: The memory itself
    kind: What the memory is about
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Memory
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['name'] = name
        _input['description'] = description
        _input['content'] = content
        _input['kind'] = kind
        variables['input'] = _input
        return self.execute(RememberMutation, variables, task=task).remember

    async def aforget(self, name: str, task: TaskLike | None=None) -> bool:
        """Forget 

Forget one of the assigner's memories by name; whether there was one

Args:
    name (str): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    bool
"""
        variables: dict[str, builtins.object] = {}
        variables['name'] = name
        return (await self.aexecute(ForgetMutation, variables, task=task)).forget

    def forget(self, name: str, task: TaskLike | None=None) -> bool:
        """Forget 

Forget one of the assigner's memories by name; whether there was one

Args:
    name (str): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    bool
"""
        variables: dict[str, builtins.object] = {}
        variables['name'] = name
        return self.execute(ForgetMutation, variables, task=task).forget

    async def aset_my_instructions(self, text: str, task: TaskLike | None=None) -> Instructions:
        """SetMyInstructions 

Replace your own standing instructions, which every assistant that answers you reads. Refused in a task

Args:
    text: What every assistant that answers you should follow, as Markdown; empty for none
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Instructions
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['text'] = text
        variables['input'] = _input
        return (await self.aexecute(SetMyInstructionsMutation, variables, task=task)).set_my_instructions

    def set_my_instructions(self, text: str, task: TaskLike | None=None) -> Instructions:
        """SetMyInstructions 

Replace your own standing instructions, which every assistant that answers you reads. Refused in a task

Args:
    text: What every assistant that answers you should follow, as Markdown; empty for none
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Instructions
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['text'] = text
        variables['input'] = _input
        return self.execute(SetMyInstructionsMutation, variables, task=task).set_my_instructions

    async def asend(self, text: str, room: IDCoercible, agent_id: str, attach_structures: list[StructureInput] | None | UnsetType=UNSET, task: TaskLike | None=None) -> Message:
        """Send 

Post a complete message into a room

Args:
    text (str): No description
    room (ID): No description
    agent_id (str): No description
    attach_structures (list[StructureInput] | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Message
"""
        variables: dict[str, builtins.object] = {}
        variables['text'] = text
        variables['room'] = room
        variables['agentId'] = agent_id
        if attach_structures is not UNSET:
            variables['attachStructures'] = attach_structures
        return (await self.aexecute(SendMutation, variables, task=task)).send

    def send(self, text: str, room: IDCoercible, agent_id: str, attach_structures: list[StructureInput] | None | UnsetType=UNSET, task: TaskLike | None=None) -> Message:
        """Send 

Post a complete message into a room

Args:
    text (str): No description
    room (ID): No description
    agent_id (str): No description
    attach_structures (list[StructureInput] | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Message
"""
        variables: dict[str, builtins.object] = {}
        variables['text'] = text
        variables['room'] = room
        variables['agentId'] = agent_id
        if attach_structures is not UNSET:
            variables['attachStructures'] = attach_structures
        return self.execute(SendMutation, variables, task=task).send

    async def acreate_provider(self, kind: ProviderKind, description: str | None | UnsetType=UNSET, name: str | None | UnsetType=UNSET, api_key: str | None | UnsetType=UNSET, api_base: str | None | UnsetType=UNSET, additional_config: Any | None | UnsetType=UNSET, task: TaskLike | None=None) -> Provider:
        """CreateProvider 

Configure a new LLM provider and list the models it offers

Args:
    description: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    name: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    kind: ProviderKind (required)
    api_key: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    api_base: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    additional_config: The `JSON` scalar type represents JSON values as specified by [ECMA-404](https://ecma-international.org/wp-content/uploads/ECMA-404_2nd_edition_december_2017.pdf).
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Provider
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        if description is not UNSET:
            _input['description'] = description
        if name is not UNSET:
            _input['name'] = name
        _input['kind'] = kind
        if api_key is not UNSET:
            _input['apiKey'] = api_key
        if api_base is not UNSET:
            _input['apiBase'] = api_base
        if additional_config is not UNSET:
            _input['additionalConfig'] = additional_config
        variables['input'] = _input
        return (await self.aexecute(CreateProviderMutation, variables, task=task)).create_provider

    def create_provider(self, kind: ProviderKind, description: str | None | UnsetType=UNSET, name: str | None | UnsetType=UNSET, api_key: str | None | UnsetType=UNSET, api_base: str | None | UnsetType=UNSET, additional_config: Any | None | UnsetType=UNSET, task: TaskLike | None=None) -> Provider:
        """CreateProvider 

Configure a new LLM provider and list the models it offers

Args:
    description: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    name: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    kind: ProviderKind (required)
    api_key: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    api_base: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text.
    additional_config: The `JSON` scalar type represents JSON values as specified by [ECMA-404](https://ecma-international.org/wp-content/uploads/ECMA-404_2nd_edition_december_2017.pdf).
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Provider
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        if description is not UNSET:
            _input['description'] = description
        if name is not UNSET:
            _input['name'] = name
        _input['kind'] = kind
        if api_key is not UNSET:
            _input['apiKey'] = api_key
        if api_base is not UNSET:
            _input['apiBase'] = api_base
        if additional_config is not UNSET:
            _input['additionalConfig'] = additional_config
        variables['input'] = _input
        return self.execute(CreateProviderMutation, variables, task=task).create_provider

    async def apull(self, model_name: str, provider: IDCoercible | None | UnsetType=UNSET, task: TaskLike | None=None) -> PullMutationPull:
        """Pull 

Pull a model into an Ollama provider, or a decision model into an Ollaya provider

Args:
    model_name: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text. (required)
    provider: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID.
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    PullMutationPull
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['modelName'] = model_name
        if provider is not UNSET:
            _input['provider'] = provider
        variables['input'] = _input
        return (await self.aexecute(PullMutation, variables, task=task)).pull

    def pull(self, model_name: str, provider: IDCoercible | None | UnsetType=UNSET, task: TaskLike | None=None) -> PullMutationPull:
        """Pull 

Pull a model into an Ollama provider, or a decision model into an Ollaya provider

Args:
    model_name: The `String` scalar type represents textual data, represented as UTF-8 character sequences. The String type is most often used by GraphQL to represent free-form human-readable text. (required)
    provider: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID.
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    PullMutationPull
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['modelName'] = model_name
        if provider is not UNSET:
            _input['provider'] = provider
        variables['input'] = _input
        return self.execute(PullMutation, variables, task=task).pull

    async def acreate_room(self, title: str | None | UnsetType=UNSET, description: str | None | UnsetType=UNSET, task: TaskLike | None=None) -> Room:
        """CreateRoom 

Open a new room

Args:
    title (str | None, optional): No description. 
    description (str | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Room
"""
        variables: dict[str, builtins.object] = {}
        if title is not UNSET:
            variables['title'] = title
        if description is not UNSET:
            variables['description'] = description
        return (await self.aexecute(CreateRoomMutation, variables, task=task)).create_room

    def create_room(self, title: str | None | UnsetType=UNSET, description: str | None | UnsetType=UNSET, task: TaskLike | None=None) -> Room:
        """CreateRoom 

Open a new room

Args:
    title (str | None, optional): No description. 
    description (str | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Room
"""
        variables: dict[str, builtins.object] = {}
        if title is not UNSET:
            variables['title'] = title
        if description is not UNSET:
            variables['description'] = description
        return self.execute(CreateRoomMutation, variables, task=task).create_room

    async def astart_message(self, room: IDCoercible, agent_id: str, parent: IDCoercible | None | UnsetType=UNSET, text: str | None | UnsetType=UNSET, task: TaskLike | None=None) -> ListMessage:
        """StartMessage 

Open a message to stream text into. Only the starting agent (same user and client) can append to or finish it.

Args:
    room (ID): No description
    agent_id (str): No description
    parent (ID | None, optional): No description. 
    text (str | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ListMessage
"""
        variables: dict[str, builtins.object] = {}
        variables['room'] = room
        variables['agentId'] = agent_id
        if parent is not UNSET:
            variables['parent'] = parent
        if text is not UNSET:
            variables['text'] = text
        return (await self.aexecute(StartMessageMutation, variables, task=task)).start_message

    def start_message(self, room: IDCoercible, agent_id: str, parent: IDCoercible | None | UnsetType=UNSET, text: str | None | UnsetType=UNSET, task: TaskLike | None=None) -> ListMessage:
        """StartMessage 

Open a message to stream text into. Only the starting agent (same user and client) can append to or finish it.

Args:
    room (ID): No description
    agent_id (str): No description
    parent (ID | None, optional): No description. 
    text (str | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ListMessage
"""
        variables: dict[str, builtins.object] = {}
        variables['room'] = room
        variables['agentId'] = agent_id
        if parent is not UNSET:
            variables['parent'] = parent
        if text is not UNSET:
            variables['text'] = text
        return self.execute(StartMessageMutation, variables, task=task).start_message

    async def aappend_message(self, message: IDCoercible, delta: str, task: TaskLike | None=None) -> ListMessage:
        """AppendMessage 

Append a delta to a streaming message. Batch deltas (every ~100-250 ms or ~30 characters) and await each call before sending the next, so they arrive in order.

Args:
    message (ID): No description
    delta (str): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ListMessage
"""
        variables: dict[str, builtins.object] = {}
        variables['message'] = message
        variables['delta'] = delta
        return (await self.aexecute(AppendMessageMutation, variables, task=task)).append_message

    def append_message(self, message: IDCoercible, delta: str, task: TaskLike | None=None) -> ListMessage:
        """AppendMessage 

Append a delta to a streaming message. Batch deltas (every ~100-250 ms or ~30 characters) and await each call before sending the next, so they arrive in order.

Args:
    message (ID): No description
    delta (str): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ListMessage
"""
        variables: dict[str, builtins.object] = {}
        variables['message'] = message
        variables['delta'] = delta
        return self.execute(AppendMessageMutation, variables, task=task).append_message

    async def afinish_message(self, message: IDCoercible, text: str | None | UnsetType=UNSET, attach_structures: list[StructureInput] | None | UnsetType=UNSET, task: TaskLike | None=None) -> ListMessage:
        """FinishMessage 

Close a streaming message. Pass the full final text so any delta lost on the way is repaired; call it in a finally block so a crashed stream never stays open.

Args:
    message (ID): No description
    text (str | None, optional): No description. 
    attach_structures (list[StructureInput] | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ListMessage
"""
        variables: dict[str, builtins.object] = {}
        variables['message'] = message
        if text is not UNSET:
            variables['text'] = text
        if attach_structures is not UNSET:
            variables['attachStructures'] = attach_structures
        return (await self.aexecute(FinishMessageMutation, variables, task=task)).finish_message

    def finish_message(self, message: IDCoercible, text: str | None | UnsetType=UNSET, attach_structures: list[StructureInput] | None | UnsetType=UNSET, task: TaskLike | None=None) -> ListMessage:
        """FinishMessage 

Close a streaming message. Pass the full final text so any delta lost on the way is repaired; call it in a finally block so a crashed stream never stays open.

Args:
    message (ID): No description
    text (str | None, optional): No description. 
    attach_structures (list[StructureInput] | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ListMessage
"""
        variables: dict[str, builtins.object] = {}
        variables['message'] = message
        if text is not UNSET:
            variables['text'] = text
        if attach_structures is not UNSET:
            variables['attachStructures'] = attach_structures
        return self.execute(FinishMessageMutation, variables, task=task).finish_message

    async def aget_chroma_collection(self, id: IDCoercible, task: TaskLike | None=None) -> ChromaCollection:
        """GetChromaCollection 

Get a single Chroma collection by ID

Args:
    id (ID): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ChromaCollection
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        return (await self.aexecute(GetChromaCollectionQuery, variables, task=task)).chroma_collection

    def get_chroma_collection(self, id: IDCoercible, task: TaskLike | None=None) -> ChromaCollection:
        """GetChromaCollection 

Get a single Chroma collection by ID

Args:
    id (ID): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    ChromaCollection
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        return self.execute(GetChromaCollectionQuery, variables, task=task).chroma_collection

    async def asearch_chroma_collection(self, search: str | None | UnsetType=UNSET, values: list[IDCoercible] | None | UnsetType=UNSET, limit: int | None | UnsetType=UNSET, offset: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[SearchChromaCollectionQueryOptions, ...]:
        """SearchChromaCollection 

List this organization's Chroma collections

Args:
    search (str | None, optional): No description. 
    values (list[ID] | None, optional): No description. 
    limit (int | None, optional): No description. Defaults to 10
    offset (int | None, optional): No description. Defaults to 0
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[SearchChromaCollectionQueryChromaCollections]
"""
        variables: dict[str, builtins.object] = {}
        if search is not UNSET:
            variables['search'] = search
        if values is not UNSET:
            variables['values'] = values
        if limit is not UNSET:
            variables['limit'] = limit
        if offset is not UNSET:
            variables['offset'] = offset
        return (await self.aexecute(SearchChromaCollectionQuery, variables, task=task)).options

    def search_chroma_collection(self, search: str | None | UnsetType=UNSET, values: list[IDCoercible] | None | UnsetType=UNSET, limit: int | None | UnsetType=UNSET, offset: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[SearchChromaCollectionQueryOptions, ...]:
        """SearchChromaCollection 

List this organization's Chroma collections

Args:
    search (str | None, optional): No description. 
    values (list[ID] | None, optional): No description. 
    limit (int | None, optional): No description. Defaults to 10
    offset (int | None, optional): No description. Defaults to 0
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[SearchChromaCollectionQueryChromaCollections]
"""
        variables: dict[str, builtins.object] = {}
        if search is not UNSET:
            variables['search'] = search
        if values is not UNSET:
            variables['values'] = values
        if limit is not UNSET:
            variables['limit'] = limit
        if offset is not UNSET:
            variables['offset'] = offset
        return self.execute(SearchChromaCollectionQuery, variables, task=task).options

    async def alist_chroma_collections(self, filter: ChromaCollectionFilter | None | UnsetType=UNSET, order: list[ChromaCollectionOrder] | None | UnsetType=UNSET, pagination: OffsetPaginationInput | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[ChromaCollection, ...]:
        """ListChromaCollections 

List this organization's Chroma collections

Args:
    filter (ChromaCollectionFilter | None, optional): No description. 
    order (list[ChromaCollectionOrder] | None, optional): No description. 
    pagination (OffsetPaginationInput | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[ChromaCollection]
"""
        variables: dict[str, builtins.object] = {}
        if filter is not UNSET:
            variables['filter'] = filter
        if order is not UNSET:
            variables['order'] = order
        if pagination is not UNSET:
            variables['pagination'] = pagination
        return (await self.aexecute(ListChromaCollectionsQuery, variables, task=task)).chroma_collections

    def list_chroma_collections(self, filter: ChromaCollectionFilter | None | UnsetType=UNSET, order: list[ChromaCollectionOrder] | None | UnsetType=UNSET, pagination: OffsetPaginationInput | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[ChromaCollection, ...]:
        """ListChromaCollections 

List this organization's Chroma collections

Args:
    filter (ChromaCollectionFilter | None, optional): No description. 
    order (list[ChromaCollectionOrder] | None, optional): No description. 
    pagination (OffsetPaginationInput | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[ChromaCollection]
"""
        variables: dict[str, builtins.object] = {}
        if filter is not UNSET:
            variables['filter'] = filter
        if order is not UNSET:
            variables['order'] = order
        if pagination is not UNSET:
            variables['pagination'] = pagination
        return self.execute(ListChromaCollectionsQuery, variables, task=task).chroma_collections

    async def aquery_documents(self, collection: IDCoercible, query_texts: Iterable[str], n_results: int, where: Any | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[Document, ...]:
        """QueryDocuments 

Search a collection for the documents most similar to some text

Args:
    collection: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID. (required)
    query_texts: One or more query texts; the union of their results is returned, deduplicated by document
    n_results: Results per query text
    where: Chroma metadata filter applied to every query
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[Document]
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['collection'] = collection
        _input['queryTexts'] = query_texts
        _input['nResults'] = n_results
        if where is not UNSET:
            _input['where'] = where
        variables['input'] = _input
        return (await self.aexecute(QueryDocumentsQuery, variables, task=task)).documents

    def query_documents(self, collection: IDCoercible, query_texts: Iterable[str], n_results: int, where: Any | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[Document, ...]:
        """QueryDocuments 

Search a collection for the documents most similar to some text

Args:
    collection: The `ID` scalar type represents a unique identifier, often used to refetch an object or as key for a cache. The ID type appears in a JSON response as a String; however, it is not intended to be human-readable. When expected as an input type, any string (such as `"4"`) or integer (such as `4`) input value will be accepted as an ID. (required)
    query_texts: One or more query texts; the union of their results is returned, deduplicated by document
    n_results: Results per query text
    where: Chroma metadata filter applied to every query
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[Document]
"""
        variables: dict[str, builtins.object] = {}
        _input: dict[str, builtins.object] = {}
        _input['collection'] = collection
        _input['queryTexts'] = query_texts
        _input['nResults'] = n_results
        if where is not UNSET:
            _input['where'] = where
        variables['input'] = _input
        return self.execute(QueryDocumentsQuery, variables, task=task).documents

    async def aget_llm_model(self, id: IDCoercible, task: TaskLike | None=None) -> LLMModel:
        """GetLLMModel 

Get a single LLM model by ID

Args:
    id (ID): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    LLMModel
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        return (await self.aexecute(GetLLMModelQuery, variables, task=task)).llm_model

    def get_llm_model(self, id: IDCoercible, task: TaskLike | None=None) -> LLMModel:
        """GetLLMModel 

Get a single LLM model by ID

Args:
    id (ID): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    LLMModel
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        return self.execute(GetLLMModelQuery, variables, task=task).llm_model

    async def asearch_llm_models(self, search: str | None | UnsetType=UNSET, values: list[IDCoercible] | None | UnsetType=UNSET, limit: int | None | UnsetType=UNSET, offset: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[SearchLLMModelsQueryOptions, ...]:
        """SearchLLMModels 

List the LLM models reachable through this organization's providers

Args:
    search (str | None, optional): No description. 
    values (list[ID] | None, optional): No description. 
    limit (int | None, optional): No description. Defaults to 10
    offset (int | None, optional): No description. Defaults to 0
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[SearchLLMModelsQueryLlmModels]
"""
        variables: dict[str, builtins.object] = {}
        if search is not UNSET:
            variables['search'] = search
        if values is not UNSET:
            variables['values'] = values
        if limit is not UNSET:
            variables['limit'] = limit
        if offset is not UNSET:
            variables['offset'] = offset
        return (await self.aexecute(SearchLLMModelsQuery, variables, task=task)).options

    def search_llm_models(self, search: str | None | UnsetType=UNSET, values: list[IDCoercible] | None | UnsetType=UNSET, limit: int | None | UnsetType=UNSET, offset: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[SearchLLMModelsQueryOptions, ...]:
        """SearchLLMModels 

List the LLM models reachable through this organization's providers

Args:
    search (str | None, optional): No description. 
    values (list[ID] | None, optional): No description. 
    limit (int | None, optional): No description. Defaults to 10
    offset (int | None, optional): No description. Defaults to 0
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[SearchLLMModelsQueryLlmModels]
"""
        variables: dict[str, builtins.object] = {}
        if search is not UNSET:
            variables['search'] = search
        if values is not UNSET:
            variables['values'] = values
        if limit is not UNSET:
            variables['limit'] = limit
        if offset is not UNSET:
            variables['offset'] = offset
        return self.execute(SearchLLMModelsQuery, variables, task=task).options

    async def alist_ll_models(self, filter: LLMModelFilter | None | UnsetType=UNSET, order: list[LLMModelOrder] | None | UnsetType=UNSET, pagination: OffsetPaginationInput | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[LLMModel, ...]:
        """ListLLModels 

List the LLM models reachable through this organization's providers

Args:
    filter (LLMModelFilter | None, optional): No description. 
    order (list[LLMModelOrder] | None, optional): No description. 
    pagination (OffsetPaginationInput | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[LLMModel]
"""
        variables: dict[str, builtins.object] = {}
        if filter is not UNSET:
            variables['filter'] = filter
        if order is not UNSET:
            variables['order'] = order
        if pagination is not UNSET:
            variables['pagination'] = pagination
        return (await self.aexecute(ListLLModelsQuery, variables, task=task)).llm_models

    def list_ll_models(self, filter: LLMModelFilter | None | UnsetType=UNSET, order: list[LLMModelOrder] | None | UnsetType=UNSET, pagination: OffsetPaginationInput | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[LLMModel, ...]:
        """ListLLModels 

List the LLM models reachable through this organization's providers

Args:
    filter (LLMModelFilter | None, optional): No description. 
    order (list[LLMModelOrder] | None, optional): No description. 
    pagination (OffsetPaginationInput | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[LLMModel]
"""
        variables: dict[str, builtins.object] = {}
        if filter is not UNSET:
            variables['filter'] = filter
        if order is not UNSET:
            variables['order'] = order
        if pagination is not UNSET:
            variables['pagination'] = pagination
        return self.execute(ListLLModelsQuery, variables, task=task).llm_models

    async def amemory_index(self, limit: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[MemoryIndexEntry, ...]:
        """MemoryIndex 

What is remembered about the person who assigned the task this request is made for. Needs the task's provenance token

Args:
    limit (int | None, optional): No description. Defaults to 200
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[MemoryIndexEntry]
"""
        variables: dict[str, builtins.object] = {}
        if limit is not UNSET:
            variables['limit'] = limit
        return (await self.aexecute(MemoryIndexQuery, variables, task=task)).memories

    def memory_index(self, limit: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[MemoryIndexEntry, ...]:
        """MemoryIndex 

What is remembered about the person who assigned the task this request is made for. Needs the task's provenance token

Args:
    limit (int | None, optional): No description. Defaults to 200
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[MemoryIndexEntry]
"""
        variables: dict[str, builtins.object] = {}
        if limit is not UNSET:
            variables['limit'] = limit
        return self.execute(MemoryIndexQuery, variables, task=task).memories

    async def arecall(self, search: str | None | UnsetType=UNSET, names: list[str] | None | UnsetType=UNSET, limit: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[Memory, ...]:
        """Recall 

What is remembered about the person who assigned the task this request is made for. Needs the task's provenance token

Args:
    search (str | None, optional): No description. 
    names (list[str] | None, optional): No description. 
    limit (int | None, optional): No description. Defaults to 5
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[Memory]
"""
        variables: dict[str, builtins.object] = {}
        if search is not UNSET:
            variables['search'] = search
        if names is not UNSET:
            variables['names'] = names
        if limit is not UNSET:
            variables['limit'] = limit
        return (await self.aexecute(RecallQuery, variables, task=task)).memories

    def recall(self, search: str | None | UnsetType=UNSET, names: list[str] | None | UnsetType=UNSET, limit: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[Memory, ...]:
        """Recall 

What is remembered about the person who assigned the task this request is made for. Needs the task's provenance token

Args:
    search (str | None, optional): No description. 
    names (list[str] | None, optional): No description. 
    limit (int | None, optional): No description. Defaults to 5
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[Memory]
"""
        variables: dict[str, builtins.object] = {}
        if search is not UNSET:
            variables['search'] = search
        if names is not UNSET:
            variables['names'] = names
        if limit is not UNSET:
            variables['limit'] = limit
        return self.execute(RecallQuery, variables, task=task).memories

    async def aget_memory(self, id: IDCoercible, task: TaskLike | None=None) -> Memory:
        """GetMemory 

Get one of the assigner's memories by ID

Args:
    id (ID): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Memory
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        return (await self.aexecute(GetMemoryQuery, variables, task=task)).memory

    def get_memory(self, id: IDCoercible, task: TaskLike | None=None) -> Memory:
        """GetMemory 

Get one of the assigner's memories by ID

Args:
    id (ID): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Memory
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        return self.execute(GetMemoryQuery, variables, task=task).memory

    async def aassigner(self, task: TaskLike | None=None) -> AssignerQueryAssigner:
        """Assigner 

Who assigned the task this request is made for: whose memories it reaches

Args:
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    AssignerQueryAssigner
"""
        variables: dict[str, builtins.object] = {}
        return (await self.aexecute(AssignerQuery, variables, task=task)).assigner

    def assigner(self, task: TaskLike | None=None) -> AssignerQueryAssigner:
        """Assigner 

Who assigned the task this request is made for: whose memories it reaches

Args:
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    AssignerQueryAssigner
"""
        variables: dict[str, builtins.object] = {}
        return self.execute(AssignerQuery, variables, task=task).assigner

    async def ainstructions(self, task: TaskLike | None=None) -> Instructions | None:
        """Instructions 

The standing instructions of the person who assigned the task this request is made for, if they wrote any. Needs the task's provenance token

Args:
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Instructions | None
"""
        variables: dict[str, builtins.object] = {}
        return (await self.aexecute(InstructionsQuery, variables, task=task)).instructions

    def instructions(self, task: TaskLike | None=None) -> Instructions | None:
        """Instructions 

The standing instructions of the person who assigned the task this request is made for, if they wrote any. Needs the task's provenance token

Args:
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Instructions | None
"""
        variables: dict[str, builtins.object] = {}
        return self.execute(InstructionsQuery, variables, task=task).instructions

    async def amy_instructions(self, task: TaskLike | None=None) -> Instructions | None:
        """MyInstructions 

Your own standing instructions, if you wrote any. Refused in a task

Args:
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Instructions | None
"""
        variables: dict[str, builtins.object] = {}
        return (await self.aexecute(MyInstructionsQuery, variables, task=task)).my_instructions

    def my_instructions(self, task: TaskLike | None=None) -> Instructions | None:
        """MyInstructions 

Your own standing instructions, if you wrote any. Refused in a task

Args:
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Instructions | None
"""
        variables: dict[str, builtins.object] = {}
        return self.execute(MyInstructionsQuery, variables, task=task).my_instructions

    async def aget_message(self, id: IDCoercible, task: TaskLike | None=None) -> Message:
        """GetMessage 

Get a single message by ID

Args:
    id (ID): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Message
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        return (await self.aexecute(GetMessageQuery, variables, task=task)).message

    def get_message(self, id: IDCoercible, task: TaskLike | None=None) -> Message:
        """GetMessage 

Get a single message by ID

Args:
    id (ID): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Message
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        return self.execute(GetMessageQuery, variables, task=task).message

    async def asearch_messages(self, search: str | None | UnsetType=UNSET, values: list[IDCoercible] | None | UnsetType=UNSET, limit: int | None | UnsetType=UNSET, offset: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[SearchMessagesQueryOptions, ...]:
        """SearchMessages 

List the messages in this organization's rooms

Args:
    search (str | None, optional): No description. 
    values (list[ID] | None, optional): No description. 
    limit (int | None, optional): No description. Defaults to 10
    offset (int | None, optional): No description. Defaults to 0
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[SearchMessagesQueryMessages]
"""
        variables: dict[str, builtins.object] = {}
        if search is not UNSET:
            variables['search'] = search
        if values is not UNSET:
            variables['values'] = values
        if limit is not UNSET:
            variables['limit'] = limit
        if offset is not UNSET:
            variables['offset'] = offset
        return (await self.aexecute(SearchMessagesQuery, variables, task=task)).options

    def search_messages(self, search: str | None | UnsetType=UNSET, values: list[IDCoercible] | None | UnsetType=UNSET, limit: int | None | UnsetType=UNSET, offset: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[SearchMessagesQueryOptions, ...]:
        """SearchMessages 

List the messages in this organization's rooms

Args:
    search (str | None, optional): No description. 
    values (list[ID] | None, optional): No description. 
    limit (int | None, optional): No description. Defaults to 10
    offset (int | None, optional): No description. Defaults to 0
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[SearchMessagesQueryMessages]
"""
        variables: dict[str, builtins.object] = {}
        if search is not UNSET:
            variables['search'] = search
        if values is not UNSET:
            variables['values'] = values
        if limit is not UNSET:
            variables['limit'] = limit
        if offset is not UNSET:
            variables['offset'] = offset
        return self.execute(SearchMessagesQuery, variables, task=task).options

    async def alist_messages(self, filter: MessageFilter | None | UnsetType=UNSET, order: list[MessageOrder] | None | UnsetType=UNSET, pagination: OffsetPaginationInput | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[ListMessage, ...]:
        """ListMessages 

List the messages in this organization's rooms

Args:
    filter (MessageFilter | None, optional): No description. 
    order (list[MessageOrder] | None, optional): No description. 
    pagination (OffsetPaginationInput | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[ListMessage]
"""
        variables: dict[str, builtins.object] = {}
        if filter is not UNSET:
            variables['filter'] = filter
        if order is not UNSET:
            variables['order'] = order
        if pagination is not UNSET:
            variables['pagination'] = pagination
        return (await self.aexecute(ListMessagesQuery, variables, task=task)).messages

    def list_messages(self, filter: MessageFilter | None | UnsetType=UNSET, order: list[MessageOrder] | None | UnsetType=UNSET, pagination: OffsetPaginationInput | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[ListMessage, ...]:
        """ListMessages 

List the messages in this organization's rooms

Args:
    filter (MessageFilter | None, optional): No description. 
    order (list[MessageOrder] | None, optional): No description. 
    pagination (OffsetPaginationInput | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[ListMessage]
"""
        variables: dict[str, builtins.object] = {}
        if filter is not UNSET:
            variables['filter'] = filter
        if order is not UNSET:
            variables['order'] = order
        if pagination is not UNSET:
            variables['pagination'] = pagination
        return self.execute(ListMessagesQuery, variables, task=task).messages

    async def aget_room(self, id: IDCoercible, task: TaskLike | None=None) -> Room:
        """GetRoom 

Get a single room by ID

Args:
    id (ID): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Room
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        return (await self.aexecute(GetRoomQuery, variables, task=task)).room

    def get_room(self, id: IDCoercible, task: TaskLike | None=None) -> Room:
        """GetRoom 

Get a single room by ID

Args:
    id (ID): No description
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    Room
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        return self.execute(GetRoomQuery, variables, task=task).room

    async def asearch_rooms(self, search: str | None | UnsetType=UNSET, values: list[IDCoercible] | None | UnsetType=UNSET, limit: int | None | UnsetType=UNSET, offset: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[SearchRoomsQueryOptions, ...]:
        """SearchRooms 

List the rooms in this organization

Args:
    search (str | None, optional): No description. 
    values (list[ID] | None, optional): No description. 
    limit (int | None, optional): No description. Defaults to 10
    offset (int | None, optional): No description. Defaults to 0
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[SearchRoomsQueryRooms]
"""
        variables: dict[str, builtins.object] = {}
        if search is not UNSET:
            variables['search'] = search
        if values is not UNSET:
            variables['values'] = values
        if limit is not UNSET:
            variables['limit'] = limit
        if offset is not UNSET:
            variables['offset'] = offset
        return (await self.aexecute(SearchRoomsQuery, variables, task=task)).options

    def search_rooms(self, search: str | None | UnsetType=UNSET, values: list[IDCoercible] | None | UnsetType=UNSET, limit: int | None | UnsetType=UNSET, offset: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[SearchRoomsQueryOptions, ...]:
        """SearchRooms 

List the rooms in this organization

Args:
    search (str | None, optional): No description. 
    values (list[ID] | None, optional): No description. 
    limit (int | None, optional): No description. Defaults to 10
    offset (int | None, optional): No description. Defaults to 0
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[SearchRoomsQueryRooms]
"""
        variables: dict[str, builtins.object] = {}
        if search is not UNSET:
            variables['search'] = search
        if values is not UNSET:
            variables['values'] = values
        if limit is not UNSET:
            variables['limit'] = limit
        if offset is not UNSET:
            variables['offset'] = offset
        return self.execute(SearchRoomsQuery, variables, task=task).options

    async def alist_rooms(self, filter: RoomFilter | None | UnsetType=UNSET, order: list[RoomOrder] | None | UnsetType=UNSET, pagination: OffsetPaginationInput | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[Room, ...]:
        """ListRooms 

List the rooms in this organization

Args:
    filter (RoomFilter | None, optional): No description. 
    order (list[RoomOrder] | None, optional): No description. 
    pagination (OffsetPaginationInput | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[Room]
"""
        variables: dict[str, builtins.object] = {}
        if filter is not UNSET:
            variables['filter'] = filter
        if order is not UNSET:
            variables['order'] = order
        if pagination is not UNSET:
            variables['pagination'] = pagination
        return (await self.aexecute(ListRoomsQuery, variables, task=task)).rooms

    def list_rooms(self, filter: RoomFilter | None | UnsetType=UNSET, order: list[RoomOrder] | None | UnsetType=UNSET, pagination: OffsetPaginationInput | None | UnsetType=UNSET, task: TaskLike | None=None) -> tuple[Room, ...]:
        """ListRooms 

List the rooms in this organization

Args:
    filter (RoomFilter | None, optional): No description. 
    order (list[RoomOrder] | None, optional): No description. 
    pagination (OffsetPaginationInput | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    list[Room]
"""
        variables: dict[str, builtins.object] = {}
        if filter is not UNSET:
            variables['filter'] = filter
        if order is not UNSET:
            variables['order'] = order
        if pagination is not UNSET:
            variables['pagination'] = pagination
        return self.execute(ListRoomsQuery, variables, task=task).rooms

    async def aroom_messages(self, id: IDCoercible, limit: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> RoomMessagesQueryRoom:
        """RoomMessages 

Get a single room by ID

Args:
    id (ID): No description
    limit (int | None, optional): No description. Defaults to 50
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    RoomMessagesQueryRoom
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        if limit is not UNSET:
            variables['limit'] = limit
        return (await self.aexecute(RoomMessagesQuery, variables, task=task)).room

    def room_messages(self, id: IDCoercible, limit: int | None | UnsetType=UNSET, task: TaskLike | None=None) -> RoomMessagesQueryRoom:
        """RoomMessages 

Get a single room by ID

Args:
    id (ID): No description
    limit (int | None, optional): No description. Defaults to 50
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    RoomMessagesQueryRoom
"""
        variables: dict[str, builtins.object] = {}
        variables['id'] = id
        if limit is not UNSET:
            variables['limit'] = limit
        return self.execute(RoomMessagesQuery, variables, task=task).room

    async def awatch_room(self, room: IDCoercible, agent_id: IDCoercible, filter_own: bool | None | UnsetType=UNSET, task: TaskLike | None=None) -> AsyncIterator[WatchRoomSubscriptionRoom]:
        """WatchRoom 

Join a room and receive its events: messages created, streamed into and finished, and agents joining or leaving

Args:
    room (ID): No description
    agent_id (ID): No description
    filter_own (bool | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    WatchRoomSubscriptionRoom
"""
        variables: dict[str, builtins.object] = {}
        variables['room'] = room
        variables['agentId'] = agent_id
        if filter_own is not UNSET:
            variables['filterOwn'] = filter_own
        async for event in self.asubscribe(WatchRoomSubscription, variables, task=task):
            yield event.room

    def watch_room(self, room: IDCoercible, agent_id: IDCoercible, filter_own: bool | None | UnsetType=UNSET, task: TaskLike | None=None) -> Iterator[WatchRoomSubscriptionRoom]:
        """WatchRoom 

Join a room and receive its events: messages created, streamed into and finished, and agents joining or leaving

Args:
    room (ID): No description
    agent_id (ID): No description
    filter_own (bool | None, optional): No description. 
    task (rath.task.TaskLike, optional): The task this call is made for; the ambient one by default.

Returns:
    WatchRoomSubscriptionRoom
"""
        variables: dict[str, builtins.object] = {}
        variables['room'] = room
        variables['agentId'] = agent_id
        if filter_own is not UNSET:
            variables['filterOwn'] = filter_own
        for event in self.subscribe(WatchRoomSubscription, variables, task=task):
            yield event.room
AddDocumentsToCollectionInput.model_rebuild()
ChatInput.model_rebuild()
ChatMessageInput.model_rebuild()
ChromaCollectionFilter.model_rebuild()
DocumentInput.model_rebuild()
LLMModelFilter.model_rebuild()
MessageFilter.model_rebuild()
RoomFilter.model_rebuild()
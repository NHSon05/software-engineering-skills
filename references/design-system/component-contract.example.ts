/** Illustrative public Button contract; integrate with the existing framework.
 * It is not a production component implementation nor a mandate to replace APIs.
 */
type ButtonIntent = "primary" | "secondary" | "destructive";
type ButtonSize = "sm" | "md" | "lg";

type ButtonContent =
  | { label: string; iconOnly?: false; accessibleName?: string }
  | { iconOnly: true; icon: unknown; accessibleName: string };

type ButtonContract = ButtonContent & {
  intent?: ButtonIntent;
  size?: ButtonSize;
  disabled?: boolean;
  pending?: boolean;
  type?: "button" | "submit" | "reset";
  // Prefer ordinary native click/submit events or current project conventions.
  onPress?: () => void;
  leadingIcon?: unknown;
  trailingIcon?: unknown;
};

// Defaults: intent=primary, size=md, type=button.
// Pending: render honest status and guard duplicate actions where appropriate.
// Focus/hover: derived from interaction, not independent visual props.
// In a real React implementation use ReactNode/native element event types,
// or preserve the existing component API instead of adding a parallel library.

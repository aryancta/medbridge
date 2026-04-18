"use client";
import * as React from "react";
import { UploadCloud, Camera } from "lucide-react";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";

export function Dropzone({
  onFile,
  disabled,
}: {
  onFile: (file: File) => void;
  disabled?: boolean;
}) {
  const inputRef = React.useRef<HTMLInputElement>(null);
  const cameraRef = React.useRef<HTMLInputElement>(null);
  const [dragging, setDragging] = React.useState(false);

  return (
    <div
      className={cn(
        "rounded-2xl border-2 border-dashed p-8 md:p-12 text-center transition-colors bg-muted/30",
        dragging
          ? "border-primary bg-primary/5"
          : "border-border hover:border-primary/50",
        disabled && "opacity-50 pointer-events-none"
      )}
      onDragOver={(e) => {
        e.preventDefault();
        setDragging(true);
      }}
      onDragLeave={() => setDragging(false)}
      onDrop={(e) => {
        e.preventDefault();
        setDragging(false);
        const f = e.dataTransfer.files?.[0];
        if (f) onFile(f);
      }}
    >
      <div className="flex justify-center mb-4">
        <div className="h-16 w-16 rounded-2xl bg-primary/10 text-primary flex items-center justify-center">
          <UploadCloud className="h-8 w-8" />
        </div>
      </div>
      <h3 className="serif text-xl font-semibold mb-1">Drop a medical document</h3>
      <p className="text-muted-foreground text-sm mb-6">
        Photo of a lab result, prescription, or discharge paper. JPG, PNG, or PDF up to 10MB.
      </p>
      <div className="flex flex-wrap items-center justify-center gap-3">
        <Button onClick={() => inputRef.current?.click()}>Choose file</Button>
        <Button variant="outline" onClick={() => cameraRef.current?.click()}>
          <Camera className="h-4 w-4" /> Use camera
        </Button>
      </div>
      <input
        ref={inputRef}
        type="file"
        accept="image/*,application/pdf"
        className="hidden"
        onChange={(e) => {
          const f = e.target.files?.[0];
          if (f) onFile(f);
        }}
      />
      <input
        ref={cameraRef}
        type="file"
        accept="image/*"
        capture="environment"
        className="hidden"
        onChange={(e) => {
          const f = e.target.files?.[0];
          if (f) onFile(f);
        }}
      />
    </div>
  );
}

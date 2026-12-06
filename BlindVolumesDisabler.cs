using System;
using MelonLoader;
using UnityEngine;

[assembly: MelonInfo(typeof(BlindVolumesDisabler), "Blind Volumes Disabler", "1.0.0", "onandoffwhat")]
[assembly: MelonGame("Schell Games", "I Expect You To Die 2")]

public sealed class BlindVolumesDisabler : MelonMod
{
    public override void OnSceneWasLoaded(int buildIndex, string sceneName)
    {
        var objects = Resources.FindObjectsOfTypeAll<GameObject>();
        for (int i = 0; i < objects.Length; i++)
        {
            GameObject obj = objects[i];
            if (obj == null || !obj.activeSelf || !obj.scene.IsValid() || !obj.scene.isLoaded)
                continue;

            string name = obj.name;
            if (name.EndsWith("_BlindVolumes", StringComparison.Ordinal) ||
                name.Equals("PlayerBlindnessVisual", StringComparison.Ordinal))
            {
                obj.SetActive(false);
                MelonLogger.Msg("Disabled " + name);
            }
        }
    }
}
